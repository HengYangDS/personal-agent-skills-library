# Live artifact re-verification

Depth for the moved-artifact, object-identity and post-patch checks in the
evidence gate. All commands are read-only unless a step says otherwise.

## A reader returned a snapshot, not the disk

File readers may serve a cached or earlier version of a path. A cheap stat is
the whole test:

```bash
stat -f '%N size=%z mtime=%Sm' -t '%Y-%m-%d %H:%M:%S' <file>
wc -l <file>; shasum -a 256 <file>
```

Compare against the size and line count the earlier read reported. Drift means
re-read before writing; a write based on the stale version silently rewrites
newer material. When the file lives in a shared evidence directory other agents
write, assume drift and re-stat immediately before the write and again after it.

## Name the git object you checked

Commit, tree, blob, index entry and worktree content are five different things,
and receipts regularly record one in another's slot. Resolve before repeating:

```bash
git cat-file -t <sha>            # commit | tree | blob
git rev-parse HEAD:<path>        # blob id of the committed content
git rev-parse :<path>            # blob id of the staged content
git rev-parse HEAD               # commit id
```

If a receipt calls a 40-character hash a commit and `git cat-file -t` says
tree, that is a wrong-kind reference, not an off-by-one.

## Staged, committed, published

`git diff` compares worktree to index; `git status` compares index to HEAD. An
empty `git diff --stat` alongside a modified status means the change is staged:

```bash
git status --porcelain=v2 -- <path>   # 1 <XY> <sub> <mH> <mI> <mW> <hH> <hI> <path>
git diff --cached -U0 -- <path> | grep -E '^(@@|[+-][^+-])'
```

In the porcelain v2 line, `M.` in `<XY>` with different `<hH>` and `<hI>` is a
staged modification; worktree equals index. Read the added and removed lines
before describing the change — they carry the actual claim.

Committed-versus-staged decays while you work, because another session can
commit or push mid-audit. Re-check to the end:

```bash
git log --oneline -3; git reflog -3
git rev-parse origin/main
git rev-list --left-right --count origin/main...HEAD
git show --format='%G?' -s <rev>     # G = signature verifies locally
```

A local `origin/main` proves the last fetch, not the live remote. Without a
network read, report remote equality as unproved and say the ref is a local
remote-tracking one. A hosting UI's `verified: false`, reason `unsigned` is a
separate claim from local `%G?`, and a verified signature does not prove the
content is correct.

## Content-hash claims

A receipt citing a "published content SHA-256" is answered by hashing the
committed blob, not the worktree file:

```bash
git cat-file blob <rev>:<path> | shasum -a 256
```

A bare `shasum` of the worktree answers a different question and will disagree
whenever local edits exist — that disagreement is the finding, not proof the
receipt is wrong.

## After a patch

- Check trailing whitespace by counting in the file (`grep -c '[[:space:]]$'
  <file>`), not by reading the patch diff. Diff views pad lines to equal width,
  so padded lines in a diff are usually display, not introduced damage.
- Keep a whole-file digest before and after to prove only the intended regions
  moved, and re-read the edited regions rather than trusting the write result.
- Confirm tracked or ignored status (`git check-ignore -v <path>`): a claim that
  an ignored evidence file is published is false no matter how clean its edits.
- Re-run the state checks above after editing. Another session may commit the
  very change you just described as "staged and unpublished".

## Multi-author evidence files

Keep every author's section intact and correct only your own text in place. To
supersede someone else's sentence, append a dated note that quotes the sentence
at issue, names the artifact that proves the correction, and lists what the pass
did not re-read, so carried-forward statements stay visibly unverified. Say
explicitly which of your own earlier inferences is withdrawn and what falsified
it; a silent rewrite leaves two incompatible records and no way to tell which
one the next reader should trust.
