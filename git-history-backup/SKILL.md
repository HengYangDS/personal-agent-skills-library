---
name: git-history-backup
description: Use when local-only git work needs backup or restore.
---

# Backing Up Git History No Remote Has

Unpushed branches, recovery branches, rebased copies and stashes live on one machine with no
second copy. This skill is the procedure for capturing them cheaply, proving they come back,
and not wrecking the repositories while doing it.

## Why bundles, not a copy of `.git`

A bundle carries only the objects the chosen refs reach. The same history that occupies tens of
gigabytes inside `.git` directories totals tens of megabytes as bundles, so a backup system can
snapshot the bundle directory every day without absorbing the repositories.

## Procedure

1. **Survey before writing anything.** Find which repositories are promisor partial clones:

   ```bash
   for g in */.git */*/.git; do r=${g%/.git}; \
     git -C "$r" config --get-regexp '^remote\..*\.promisor$' 2>/dev/null | grep -q true && echo "$r"; done
   ```

   Configuration only — this reads no object. See `references/partial-clones.md` before running
   any other git command across those repositories.

2. **Count what each repository actually needs** with
   `git -C <repo> rev-list --count --branches --tags --not --remotes`. This form walks commits and
   trees the clone already holds, so it is safe on a partial clone. Skip a repository only when
   the count is 0.

3. **Write one bundle per repository**, excluding what a remote already reaches:

   ```bash
   git -C "$repo" bundle create "$name.bundle" --branches --tags --not --remotes
   git -C "$repo" bundle create "$name.bundle" --filter=blob:none --branches --tags --not --remotes
   ```

   Use the second form for a promisor partial clone. Write to `$name.bundle.tmp`, then run
   `git -C <repo> bundle verify <tmp>` — it reads only local objects, so it is safe on a partial
   clone — and `mv` into place only when it passes. Discard a bundle that fails verification and
   count it as a failure: keeping it means the backup reports success while holding a file that
   restores nothing. The temp-then-mv shape also keeps an interrupted run from leaving a
   half-written file under the final name.

4. **Record a manifest** as you go: repository, commit count, byte size, sha256, and the bundle's
   own absolute path. Downstream verification and stale-file cleanup both read this file.

5. **Remove only bundles the manifest no longer lists**, and compare by the same key the manifest
   records — the full path. A cleanup that greps for `$(basename "$f")` against a manifest holding
   paths deletes every file it just wrote and still reports success.

6. **Report what you excluded**, in a file the owner can read: the exact repository and ref, and
   why. A silent skip is indistinguishable from data loss later.

## Work that is not a commit yet

A bundle carries commits reachable from the refs you name. Staged changes, unstaged edits and
untracked files are in no bundle, no remote and no `.git` object, so a repository can report zero
local-only commits and still hold days of unshipped work — the part most likely to be lost and the
part nobody can re-derive. Cover it in the same backup job, ahead of the snapshot.

- **Enumerate worktrees with `git worktree list --porcelain` per repository, never by scanning
  repository roots.** A linked worktree can live outside the repository family, under the tool
  that created it: on this host `~/.codex/worktrees/<window>/<repo>` (Codex keeps them while
  `worktree-auto-cleanup-enabled` is false), `~/projects/.claude/worktrees/<repo>/<session>` and
  `~/projects/<repo>-worktrees/<name>`. Those are often the oldest and dirtiest trees, and a scan of
  repository roots misses them while the run still succeeds. They share the repository's object
  store, so they are checkouts, not copies.
- **Size it before reporting it.** Read the two columns of `git status --porcelain` separately
  (`M ` staged only, ` M` unstaged only, `??` untracked); a staged-only change shows nothing in
  `git diff`, so measure it with `git diff --cached --stat`. Rule out whitespace and mode churn with
  `--ignore-all-space --ignore-cr-at-eol`, and weigh the exposure in bytes, not files: untracked
  build output can outweigh months of source edits.
- **Archive the files as they are on disk; do not commit, stage or stash.** A file on disk holds
  its staged plus unstaged content, so one archive covers both. `git stash create` covers tracked
  changes only and needs a ref to stay reachable. Which work to keep is the owner's judgement.
- **Write the status listing to a file, never through `$(...)`.** `git status --porcelain
  --no-renames -z` separates paths with NUL bytes, and command substitution drops them: every path
  runs together into one line, the archive comes out empty, and the run reports success. Redirect
  to a file and convert with `tr '\0' '\n'`. `--no-renames` keeps each record one path.
- **Keep only paths that exist.** A staged deletion has no content, so the archive holds fewer files
  than `status` counted; state that arithmetic rather than reporting a shortfall.
- **Record branch and HEAD beside each archive.** Without them a restored pile of files cannot be
  placed back on anything.
- **Write the archives inside a directory the backup already snapshots**, so the source list stays
  unchanged, and prune whole dated run directories by age.
- **Bound each archive by the store's per-file cap.** A store that skips files above a size still
  reports success, so one bulk file (a rendered video, a narration WAV) can take a whole worktree's
  archive out of the backup, source changes included. Read the cap from the store's own policy; see
  `backup-and-restore-verification`.
- **Give the step its own last-run record and alarm on it**, not on file mtimes, and count with
  `wc -l <file` rather than `grep -c … || echo 0` (on zero matches `grep -c` prints `0` and exits
  non-zero, so the fallback adds a second line).
- **Verify by extracting one archive into scratch and hashing files against the live tree.** A
  tarball that opens is not the same claim as files that match.

`references/uncommitted-work-archives.md` has the enumeration, archive, manifest, last-run and
restore-drill commands. On this host `~/.local/libexec/agent/worktree-snapshots.sh` (source:
`agentic-workstation-notes/libexec/`) is the deployed producer: it writes into
`~/.local/state/git-bundles/worktrees/<date>/` with `manifest.tsv` and `last-run.txt`, runs inside
the backup job before the snapshot, and is read-only against the repositories. Read it before
changing it rather than writing a second one.

## Scheduling the rebuild alongside the backup

A backup system snapshots the bundle directory, so the rebuild must be a step in that same
job and ahead of the snapshot. A snapshot that fires first stores whatever the last manual
run left behind, and every later daily snapshot copies that stale set faithfully.

- **Run the rebuild inside the backup job**, not on an independent timer. Two timers drift
  apart, and neither output says which one ran last.
- **Have the rebuild write a one-line last-run record** (timestamp, counts by outcome) and
  judge freshness from that record, not from bundle mtimes. When the rebuild fails inside
  the backup job the snapshot still succeeds and reports a clean run over unchanged files,
  so a green backup is not evidence that the bundles are current.
- **Record outcomes separately** — rebuilt, skipped-no-local-refs, partial-clone, failed —
  because one aggregate "ok" hides a repository that quietly moved from rebuilt to skipped.
- **Read the snapshot of the bundle directory back** after the first scheduled run: a
  directory wired into the source list but emptied by an exclude rule still snapshots as a
  success and reports coverage it does not have.

## Recovery, and how to verify it

```bash
git clone --no-checkout --filter=blob:none "$(git -C "$repo" remote get-url origin)" clone
git -C clone fetch "$bundle" 'refs/heads/*:refs/rec/*' 'refs/tags/*:refs/rectags/*'
```

- **Fetch tags as well as heads.** Annotated tags can carry dozens of commits of their own; a
  heads-only fetch looks successful and silently loses that history.
- **Compare sets, never counts.** `comm -23 <(source rev-list ... | sort) <(recovered rev-list ... | sort)`
  must be empty. The recovered count overshoots because the fetch also brings history the
  tracking refs made reachable, and a set comparison is the only thing that answers "did every
  commit come back".
- **List the recovered refs with a recursive glob.** `refs/rec/*` matches one path segment, so a
  branch named `feat/x` is invisible to it: the recovered set comes back empty and the comparison
  reports total loss that never happened. Use `--glob='refs/rec/**'` for heads and
  `--glob='refs/rectags/**'` for tags on the recovered side.
- **Verify a bundle against its own repository** with `git -C <repo> bundle verify <file>`; it reads
  only local objects, so it is safe on a partial clone.
- **A partial-clone bundle needs a clone of the same repository** to supply file content on demand.
  Say so in the manifest, or a future restore looks broken when it is working as designed.
- **Drill every filtered bundle, not a sample.** A `--filter=blob:none` bundle carries commits and
  trees only, so its restore path differs from a complete bundle's and one passing drill says
  nothing about the next file. Record pass or fail per bundle; "the script exited 0" is not a
  coverage claim. When a repository was skipped, confirm the skip with the `rev-list` count from
  step 2 — a partial clone with no bundle and zero local-only commits is a correct result, while
  one holding commits and no bundle is the failure this survey exists to catch.
- **Drill into a scratch directory and remove it afterwards.** A clone per repository adds up fast;
  one large repository cloned to drill several bundles can leave hundreds of megabytes behind. The
  bundles are the durable artifact, not those clones.

## Pitfalls

- **`--not` must precede the positive refs.** `bundle create out refs/heads/* --not --remotes`
  silently bundles everything and looks like success.
- **Never name remote tip SHAs in `--not` on a partial clone.** `--not <sha>` asks git to resolve an
  object it may not hold, which makes a promisor clone fetch. Exclude with `--remotes` instead.
- **`refs/remotes/<remote>/<branch>` corresponds to the remote's `refs/heads/<branch>`, not
  `refs/<branch>`.** `ls-remote` prints fully qualified names, so rebuild the `refs/heads/` prefix
  rather than reusing what follows `refs/remotes/<remote>/`. Getting this wrong makes every healthy
  tracking ref look like a deleted branch.
- **Treat a stale tracking ref as a claim, not proof.** A branch deleted upstream leaves its commits
  reachable through `refs/remotes/<remote>/<branch>`, so `--not --remotes` counts them as backed up
  by the remote when nothing has them. Name those refs for the owner; whether discarded commits
  deserve keeping is their call, not a technical fact.
- **An empty array expands to an unbound-variable error under `set -u`.** `("${flags[@]}")` on an
  empty array aborts the script mid-run. Write the two command variants out explicitly.
- **Put a deadline around every per-repository command.** A loop over dozens of repositories with
  one slow remote otherwise runs until whatever supervises it gives up, and the run leaves no
  result at all.
- **Ask `ls-remote` to name stale refs, never to build the exclusion set.** The exclusion set is
  `--not --remotes`; the remote listing is compared by ref NAME (remembering the `refs/heads/`
  prefix) and written to a file the owner can act on. Feeding those SHAs back into `--not` is the
  partial-clone trap above in different words, and on a repository serving tens of thousands of
  refs it turns one command into a multi-gigabyte download.

## When a git process runs away

- **Kill the whole descendant tree, then confirm nothing respawned.** `git fetch` re-spawns, and an
  orphaned `rev-list` or `index-pack` keeps fetching on its own. Verify with `pgrep`, not with the
  kill's exit code.
- **Clear the temporary packs it left**: remove `.git/objects/pack/tmp_pack_*`, then check
  `git count-objects -vH` reports `size-garbage: 0`.
- **Prove the repository still works** with `git fsck --connectivity-only` and by reading the HEAD
  tree. A partially-fetched pack file changing `size-pack` is not by itself evidence of lost history.

## Verification checklist

- [ ] Every partial clone bundled with `--filter=blob:none`, or skipped with a confirmed zero count
- [ ] Every bundle passes `bundle verify` against its own repository
- [ ] Manifest commit count agrees with what the repository reports for those refs
- [ ] Every bundle was drilled back, result recorded per bundle — 0 missing by set difference
- [ ] Every worktree enumerated through `git worktree list`; each dirty one archived with branch
      and HEAD, its file count reconciled against `status` minus staged deletions, and one archive
      extracted and hash-compared against the live tree
- [ ] Excluded refs and repositories named in a file, with the reason
- [ ] No `tmp_pack_*` residue and no surviving git process

## Scripts

`scripts/verify-bundles.sh` reads a manifest and checks integrity plus count agreement in one
read-only pass. Run it after every rebuild; a count mismatch usually means the repositories moved
on after the bundles were written.
