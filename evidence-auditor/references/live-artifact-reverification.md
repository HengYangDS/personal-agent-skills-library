# Live artifact re-verification

Depth for the moved-artifact, object-identity, content-hash and post-patch
checks in the evidence gate, including how to tell a deployed copy from the
source that claims to publish it. All commands are read-only unless a step says
otherwise.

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

## Check reachability from the claimed ref

Use exact object IDs or ref names. Check that the commit object is available,
then check the specific ref named in the claim.

```bash
git cat-file -t "$REV"
git merge-base --is-ancestor "$REV" "$TIP"
git for-each-ref --contains "$REV" --format='%(refname)'
```

For the ancestry check, exit 0 means the commit is reachable from the supplied
tip and exit 1 means it is outside that tip's history. A higher exit status
means the check failed. The ref listing covers local refs. Verify the
specific ref on the forge separately when publication is the claim.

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

The same bytes also yield three different digests, so a mismatch may mean the
receipt measured a different flavour rather than that the content differs: the
git blob id is SHA-1 over `blob <len>\0` plus the content (`git rev-parse
<rev>:<path>`), a framed SHA-256 is taken over those same `blob …\0` bytes, and
a content SHA-256 covers the content alone. Reproduce the flavour the receipt
names before calling it wrong, and name the flavour you computed when you report
one.

## Compare inventory members

`git ls-tree -r` lists descendant leaves by default, including symlinks and
Git links. Add `-t` when directory entries matter. A count of distinct blobs
deduplicates object IDs of entries with type `blob`. A manifest may describe a
different path set because it excludes links or retains generated files.
Name the filter and the source for each count.

To compare two Git snapshots, use the raw diff. Each row carries the two modes
and object IDs. A modified path may change its content, its mode, or both.

```bash
git diff --raw --no-abbrev --no-renames --no-ext-diff "$OLDER" "$NEWER" -- "$PACKAGE_PATH"
```

For a machine comparison with a manifest, use NUL-delimited Git output
(`git ls-tree -rz` or `git diff --raw -z`) and compare the literal path sets.
Then compare the file mode and digest on common paths. Capture each side
against its exact snapshot or live readback.

## A deployed copy is not its source

Auditing something a consumer loads means hashing what the consumer loads, not
the checkout that claims to publish it. The install is usually reached through a
link, so resolve its root and inventory the package's regular files:

```bash
ls -ld "$DEPLOYED_PATH"
package_root=$(cd -P -- "$DEPLOYED_PATH" && pwd -P) &&
  find -P "$package_root" -type f -exec shasum -a 256 {} +
```

Record nested symlink targets separately. The inventory above stays within
the resolved directory and does not follow nested links.

Compare the inventory as well as the bytes. A source tree and an install can
agree on every shared file and still differ in file count, and the extra file is
often the one a relative link in the body points at.

Two findings this produces, both reportable as facts:

- The recorded source no longer reproduces the deployed bytes. Either the
  install was edited in place or the source lags it. State which side you hashed
  and that the source-ref claim no longer holds; do not assume the source is
  authoritative because it is a checkout.
- The body's relative links resolve only inside the install. A reader working
  from the source hits a dangling path even though the install is
  self-consistent.

A file's mtime under the install says when it was written, never who wrote it
or whether a release produced it — do not upgrade a timestamp to provenance. And
the copy a session loaded at startup can be older than the copy on disk now:
re-read the body before claiming what the instructions say, and name the digest
you read.

A pinned snapshot identifies the recovery input. To claim it matches the
current installation, compare its package inventory, bytes and modes with
fresh deployed reads. An older pin can remain valid for rollback after
production moves on.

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
