# Archives for staged and untracked work

A bundle carries commits only. This is the companion capture for everything that is not a commit
yet, written per worktree and read back per worktree.

## Enumerate every worktree

```bash
cd "$ROOT" || exit 1
for gitdir in */.git */*/.git; do
  [ -d "$gitdir" ] || continue
  repo="${gitdir%/.git}"
  git -C "$repo" worktree list --porcelain 2>/dev/null |
    awk '/^worktree /{print substr($0, 10)}'
done
```

`git worktree list` is the only complete answer. A linked worktree can sit anywhere on disk: beside
the repository as part of a lane convention, under a hidden directory an agent tool owns, or under
one application's root. A runtime that creates a worktree per parallel session and ships with
automatic cleanup disabled leaves those trees behind after the session closes, so the oldest dirty
trees on a host are frequently in an application-managed root rather than in the source tree. Any
enumerator that walks repository roots alone reports "no dirty work" while those sit there.

Two more things to read per worktree, because the archive is only interpretable with them:
`git -C "$wt" branch --show-current` (empty on a detached HEAD — record `detached`) and
`git -C "$wt" rev-parse HEAD`.

## List the paths that exist

```bash
st="$RUN/$name.status"
git -C "$wt" status --porcelain --no-renames -z >"$st" 2>/dev/null
tr '\0' '\n' <"$st" | cut -c4- >"$RUN/$name.list"
```

- **Redirect, never capture.** `status=$(git status --porcelain -z)` in a shell variable loses every
  NUL separator, so the whole worktree becomes one path, `tar` archives nothing, and the failure
  looks like an empty repository rather than a parsing bug.
- **`--no-renames`.** A rename otherwise occupies two NUL-separated fields, so a positional read
  pairs the new path of one entry with the status of the next.
- **`cut -c4-`** drops the two status columns and the space. Do not strip quotes; with `-z` git does
  not quote paths.
- **Filter to paths that exist.** A staged deletion has no content, and `tar -T` fails the whole
  archive when given a missing name. Skip those, and expect the archived count to be smaller than
  `status` reported.

## Archive, and prove the archive is readable

```bash
n=$(wc -l <"$present" | tr -d ' ')
[ "$n" -gt 0 ] || continue
tar -czf "$RUN/$name.tar.gz" -C "$wt" -T "$present" && tar -tzf "$RUN/$name.tar.gz" >/dev/null
```

A `tar` that wrote zero bytes still exits 0 when its list is empty, so gate on the count first and
re-read the archive with `tar -tzf` before recording it. Delete a failing archive and count it as a
failure: an archive that cannot be listed is a backup that restores nothing.

Put `$RUN` inside a directory the backup job already snapshots. The source list stays unchanged,
and the nightly job carries the archives without anyone widening the scope.

## Manifest, one row per worktree, one run directory per day

```
date  repo  worktree  branch  head  files  bytes  archive
```

The manifest is what a restore reads and what a count in the log is checked against. Record the
absolute worktree path, not the directory name: two repositories can produce the same worktree
directory name, and a restore that guesses the parent is a restore to the wrong place.

Prune a whole run directory by age rather than individual files, so a half-written day cannot
survive as a fragment of itself. Exercise the prune in a sandbox first with dated decoys — a
directory named for a date is not evidence that its mtime agrees, and `find -mtime` reads mtime.

## Last-run record

```
<timestamp> worktrees=<n> files=<n> bytes=<n> failed=<n>
```

A health check reads this line and alarms when it is missing, unreadable, older than the backup
interval, or reports `failed` above zero. Its absence matters more than its numbers: when the step
stops running, the snapshot keeps succeeding over the previous day's archives and reports a clean
backup of work that is no longer being captured.

## Restore drill

1. **Extract every archive and compare against the files still in place.** Sample a few paths per
   archive, hash both sides, and require zero mismatches. Record the result per archive; "the
   script exited 0" is not a coverage claim.
2. **Then restore one archive from the backup repository itself with an empty cache**, so the bytes
   provably come from the stored copy rather than from a local staging cache. Watch the cache grow
   by roughly the archive's size as the confirmation.
3. **Restore to a target name with no archive suffix.** A backup tool that sees `.tar.gz` on the
   destination writes an archive *around* the bytes instead of the bytes, so the restored file is
   slightly larger and hashes differently — which reads as corruption in the stored copy. Restore
   to `x.bin` and compare.

A bucket of archives also needs a stated restore path for a human: extract, then copy the files
back over the worktree they came from. Say that in the run record, because a directory of dated
archives is otherwise unreadable to whoever needs it in a hurry.
