"""
Fetch all PR conversation comments + reviews + review threads (inline threads)
for the PR associated with the current git branch, by shelling out to:

  gh api graphql

Requires:
  - an already authorized gh CLI identity
  - current branch has an associated (open) PR

Usage:
  python fetch_comments.py > pr_comments.json
"""

from __future__ import annotations

import json
import os
import signal
import subprocess
import time
from typing import Any
from urllib.parse import urlparse

DEFAULT_CALL_TIMEOUT_SECONDS = 20.0
MAX_PAGES = 20
FETCH_DEADLINE_SECONDS = 60.0

QUERY = """\
query(
  $owner: String!,
  $repo: String!,
  $number: Int!,
  $commentsCursor: String,
  $reviewsCursor: String,
  $threadsCursor: String
) {
  repository(owner: $owner, name: $repo) {
    pullRequest(number: $number) {
      number
      url
      title
      state

      # Top-level "Conversation" comments (issue comments on the PR)
      comments(first: 100, after: $commentsCursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          body
          createdAt
          updatedAt
          author { login }
        }
      }

      # Review submissions (Approve / Request changes / Comment), with body if present
      reviews(first: 100, after: $reviewsCursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          state
          body
          submittedAt
          author { login }
        }
      }

      # Inline review threads (grouped), includes resolved state
      reviewThreads(first: 100, after: $threadsCursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          isResolved
          isOutdated
          path
          line
          diffSide
          startLine
          startDiffSide
          originalLine
          originalStartLine
          resolvedBy { login }
          comments(first: 100) {
            pageInfo { hasNextPage endCursor }
            nodes {
              id
              body
              createdAt
              updatedAt
              author { login }
            }
          }
        }
      }
    }
  }
}
"""


def _run(
    cmd: list[str],
    stdin: str | None = None,
    *,
    timeout_seconds: float = DEFAULT_CALL_TIMEOUT_SECONDS,
) -> str:
    env = os.environ.copy()
    env["GH_PROMPT_DISABLED"] = "1"
    process = subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE if stdin is not None else subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
        start_new_session=True,
    )
    try:
        stdout, stderr = process.communicate(input=stdin, timeout=timeout_seconds)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        process.communicate()
        raise RuntimeError("gh command timed out") from None
    if process.returncode != 0:
        lowered = stderr.lower()
        if "http 401" in lowered or "authentication" in lowered:
            reason = "authentication unavailable"
        elif "http 403" in lowered or "forbidden" in lowered:
            reason = "permission denied"
        else:
            reason = f"exit {process.returncode}"
        raise RuntimeError(f"gh command failed: {reason}")
    return stdout


def _run_json(
    cmd: list[str],
    stdin: str | None = None,
    *,
    timeout_seconds: float = DEFAULT_CALL_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    out = _run(cmd, stdin=stdin, timeout_seconds=timeout_seconds)
    try:
        return json.loads(out)
    except json.JSONDecodeError as e:
        raise RuntimeError("gh command returned invalid JSON") from e


def _ensure_gh_authenticated() -> None:
    try:
        _run(["gh", "auth", "status"])
    except RuntimeError:
        raise RuntimeError(
            "gh CLI authorization unavailable; stop without an interactive login"
        ) from None


def gh_pr_view_json(fields: str) -> dict[str, Any]:
    # fields is a comma-separated list like: "number,url"
    return _run_json(["gh", "pr", "view", "--json", fields])


def get_current_pr_ref() -> tuple[str, str, int]:
    """
    Resolve the PR's base repository from its canonical URL.

    The PR number belongs to the base repository, not to a forked head.
    """
    pr = gh_pr_view_json("number,url")
    number = int(pr["number"])
    parsed = urlparse(pr["url"])
    parts = [part for part in parsed.path.split("/") if part]
    if (
        parsed.scheme not in ("http", "https")
        or not parsed.netloc
        or parsed.username
        or len(parts) != 4
        or parts[2] != "pull"
        or not parts[0]
        or not parts[1]
        or not parts[3].isdigit()
        or int(parts[3]) != number
    ):
        raise RuntimeError("gh returned an invalid pull-request URL")
    owner, repo = parts[:2]
    return owner, repo, number


def gh_api_graphql(
    owner: str,
    repo: str,
    number: int,
    comments_cursor: str | None = None,
    reviews_cursor: str | None = None,
    threads_cursor: str | None = None,
    timeout_seconds: float = DEFAULT_CALL_TIMEOUT_SECONDS,
) -> dict[str, Any]:
    """
    Call `gh api graphql` using -F variables, avoiding JSON blobs with nulls.
    Query is passed via stdin using query=@- to avoid shell newline/quoting issues.
    """
    cmd = [
        "gh",
        "api",
        "graphql",
        "-F",
        "query=@-",
        "-F",
        f"owner={owner}",
        "-F",
        f"repo={repo}",
        "-F",
        f"number={number}",
    ]
    if comments_cursor:
        cmd += ["-F", f"commentsCursor={comments_cursor}"]
    if reviews_cursor:
        cmd += ["-F", f"reviewsCursor={reviews_cursor}"]
    if threads_cursor:
        cmd += ["-F", f"threadsCursor={threads_cursor}"]

    return _run_json(cmd, stdin=QUERY, timeout_seconds=timeout_seconds)


def fetch_all(
    owner: str,
    repo: str,
    number: int,
    *,
    max_pages: int = MAX_PAGES,
    deadline_seconds: float = FETCH_DEADLINE_SECONDS,
) -> dict[str, Any]:
    conversation_comments: list[dict[str, Any]] = []
    reviews: list[dict[str, Any]] = []
    review_threads: list[dict[str, Any]] = []

    comments_cursor: str | None = None
    reviews_cursor: str | None = None
    threads_cursor: str | None = None
    comments_done = False
    reviews_done = False
    threads_done = False

    pr_meta: dict[str, Any] | None = None
    seen_cursors: set[tuple[str | None, str | None, str | None]] = set()
    deadline = time.monotonic() + deadline_seconds
    page_count = 0

    while True:
        if page_count >= max_pages:
            raise RuntimeError("pagination limit reached; comments incomplete")
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise RuntimeError("comment fetch timed out; comments incomplete")
        page_count += 1
        payload = gh_api_graphql(
            owner=owner,
            repo=repo,
            number=number,
            comments_cursor=comments_cursor,
            reviews_cursor=reviews_cursor,
            threads_cursor=threads_cursor,
            timeout_seconds=min(DEFAULT_CALL_TIMEOUT_SECONDS, remaining),
        )

        if payload.get("errors"):
            raise RuntimeError("GitHub GraphQL returned errors; comments incomplete")

        repository = (payload.get("data") or {}).get("repository") or {}
        pr = repository.get("pullRequest")
        if not pr:
            raise RuntimeError("pull request not found in the base repository")
        if pr_meta is None:
            pr_meta = {
                "number": pr["number"],
                "url": pr["url"],
                "title": pr["title"],
                "state": pr["state"],
                "owner": owner,
                "repo": repo,
            }

        c = pr["comments"]
        r = pr["reviews"]
        t = pr["reviewThreads"]
        if not comments_done:
            conversation_comments.extend(c.get("nodes") or [])
            comments_done = not c["pageInfo"]["hasNextPage"]
            comments_cursor = None if comments_done else c["pageInfo"]["endCursor"]
            if not comments_done and not comments_cursor:
                raise RuntimeError("pagination cursor missing; comments incomplete")

        if not reviews_done:
            reviews.extend(r.get("nodes") or [])
            reviews_done = not r["pageInfo"]["hasNextPage"]
            reviews_cursor = None if reviews_done else r["pageInfo"]["endCursor"]
            if not reviews_done and not reviews_cursor:
                raise RuntimeError("pagination cursor missing; reviews incomplete")

        if not threads_done:
            for thread in t.get("nodes") or []:
                if thread["comments"]["pageInfo"]["hasNextPage"]:
                    raise RuntimeError(
                        "thread comments incomplete; nested pagination is not supported"
                    )
            review_threads.extend(t.get("nodes") or [])
            threads_done = not t["pageInfo"]["hasNextPage"]
            threads_cursor = None if threads_done else t["pageInfo"]["endCursor"]
            if not threads_done and not threads_cursor:
                raise RuntimeError("pagination cursor missing; threads incomplete")

        cursors = (comments_cursor, reviews_cursor, threads_cursor)
        if comments_done and reviews_done and threads_done:
            break
        if cursors in seen_cursors:
            raise RuntimeError("repeated cursor; comments incomplete")
        seen_cursors.add(cursors)

    assert pr_meta is not None
    return {
        "pull_request": pr_meta,
        "conversation_comments": conversation_comments,
        "reviews": reviews,
        "review_threads": review_threads,
    }


def main() -> None:
    _ensure_gh_authenticated()
    owner, repo, number = get_current_pr_ref()
    result = fetch_all(owner, repo, number)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
