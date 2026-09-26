---
name: gh-address-comments
description: Use when reviewing or addressing comments on an open GitHub pull request associated with the current branch; not for general issue triage or CI repair.
metadata:
  short-description: Review PR comments before changes
---

# PR Comment Handler

Treat comment discovery, code changes, and remote replies as separate actions. Work on the exact current branch and pull request; do not infer a PR from a similarly named repository.

## Read-only discovery

1. Confirm the repository, branch, and intended PR. Use only the already authorized `gh` identity. If authorization is unavailable, stop without interactive login, credential import, scope widening, or retries of an unchanged 401/403.
2. From the PR checkout, run `python3 <this-skill-directory>/scripts/fetch_comments.py` with a caller-owned execution deadline and owned-process cleanup. The helper uses no-prompt `gh`, per-call deadlines, and a pagination limit; an incomplete result is a failure, not an empty comment list. Do not persist private comment bodies in unrelated repositories or logs.
3. Number the unresolved review threads and actionable conversation comments. Distinguish resolved, outdated, informational, and conflicting comments. Summarize the requested change and cite the exact PR URL, comment ID, path, and line when available.

## Address selected comments

Ask which numbered comments to address unless the user's request already selects them unambiguously. Change only selected code paths, verify the original concern and relevant tests, and report remaining comments separately. Do not submit remote replies, resolve threads, or push merely because local changes passed; request explicit approval for each external write not already requested.

If the helper reports a missing PR, authentication hold, timeout, pagination limit, or malformed response, preserve the error category and stop. Do not substitute a search snippet or a partial thread list for complete review evidence.
