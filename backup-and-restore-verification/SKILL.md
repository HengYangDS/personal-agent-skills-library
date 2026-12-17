---
name: backup-and-restore-verification
description: Use when verifying backups, restore drills, or data-protection coverage.
---

# Backup and Restore Verification

A machine or a project is protected only when a restore has been proved. A backup
job's success line says nothing about that, and reporting "backed up" on the
strength of a green status is the failure this skill exists to prevent.

## 1. Keep four claims apart, and evidence each one

| Claim | What actually proves it |
|---|---|
| The job runs | its scheduler entry, and a status file with a timestamp |
| The job succeeded | that status file's own success fields, read now |
| It captured this data | the repository's own snapshot listing, matching the declared sources |
| It can be restored | a restore into a scratch place, compared byte-for-byte |

Report the strongest claim you have evidence for, and name the one you do not.

## 2. Read the job's record, never the scheduler's opinion

Read the status file the backup tool writes and the tool's own listing command.
An exit code, a "last run ok" field, or a scheduler's green dot each prove only
the process ended. If the tool reports a completed snapshot, quote its own
timestamp and size; if it only reports an exit status, say the snapshot is
unproven.

Check that the last successful run is recent enough to still be this machine's
state, and whether the copy has left the machine: a repository that sits on the
same disk, or in a sync folder whose upload is still pending, is one copy, not
two.

## 3. Derive coverage independently of the job

Count the inputs from the backup tool's own declared source list, then count the
roots the latest snapshot actually contains, and compare. Equal counts with zero
missing paths is the invariant worth asserting; a per-item list is what you show
when they differ.

- A commented-out line or a moved directory drops an item while every run still
  says success, so the count check is the cheap detector for silent shrink.
- **Cross-check the bytes, not just the counts.** When the job writes derived artifacts
  before the snapshot (archives, bundles, exports), the bytes their status line reports
  must reappear as the snapshot's growth. A status saying `bytes=N failed=0` speaks for
  the writer, not the store; a measured gap is a finding, not rounding. Work it both
  ways — where did what I added go, and what is on disk in the source but absent from
  the snapshot. That is how the 405 MB archive in Standing traps was found.
- Know what is excluded by policy rather than by accident: most tools ship global
  ignore rules (logs, caches, package directories) and a **per-file size cap** that skip
  real files without mentioning it. Read the policy before telling anyone a file is captured.
- **Count what the jobs capture, not what repository roots contain.** Staged and
  untracked work lives per worktree, so a source list built from repository roots misses
  it; the procedure is in `git-history-backup` ("Work that is not a commit yet").
- Changing the source list is the owner's decision, not maintenance. Propose the
  addition with its size and what it protects; do not add it on your own.

## 4. Restore drill: compare at the snapshot's moment, not at now

Files written after the snapshot differ by definition. Comparing the restored
tree with the live tree directly manufactures differences that look like
damage, so cut the comparison at the snapshot's start time:

1. Restore the snapshot into a scratch directory and record its start time.
2. For every restored file, if the live file's mtime is newer than that start
   time, skip it and say so — it changed legitimately after the snapshot.
3. Hash every remaining file on both sides (sha256) and compare. `cmp` one
   small file as a byte-level spot check.
4. Also verify the shape: file, directory and symlink counts against the
   repository's own listing.

The pass condition is "0 differing among the files that could not have changed",
stated with both numbers. "Restore completed" without a comparison is not a
drill.

## 5. Prove an archive's content by restoring it, not by its size

For a bundle, tarball or repository file written as a backup, verify it and then
fetch it into a fresh clone of the same origin and compare tips or hashes. A
file whose size looks plausible can be empty of the refs you meant to protect,
and a listing command that reports a commit count proves only what the writer
recorded at write time.

## 6. Finish the drill

A drill writes real data. Delete the scratch tree in the same batch, then confirm
it is gone and the scratch parent is back to its prior size. Leftover restores
are indistinguishable from a second uncontrolled copy later. A clone of a large
repository makes this non-trivial: seven git-bundle drills left 219 MB, one of
them a full `hermes-agent` clone. The bundles are the durable artifact.

**Drill every bundle, and record the result per bundle.** One passing sample says
little about the next, and a filtered bundle fails differently from a complete
one. On 2026-12-11 all 7 `--filter=blob:none` bundles here returned 0 missing
commits — archify, hermes-agent, multica, xgrammar, plus repowise, semantica and
skills-manager earlier.

**A promisor repository with no bundle is a result, not a gap** when the builder
skipped it. Confirm the zero with `rev-list --branches --tags --not --remotes`
before calling it nothing-to-do: three of this workstation's ten partial clones
(claude-skills, mlx-audio, skillsgate) genuinely have no local-only commits. A
missing bundle for a repository that *does* have them is the failure to catch.

## 7. An uploaded file is not necessarily a readable one

A cloud store can keep the bytes and still be unreadable from this machine, and nothing in a
normal backup run notices. Measured 2026-12-14 on this workstation's kopia repository in iCloud
Drive, using `brctl evict` on one 21.8 MB pack:

- Reading the evicted file returns **zero bytes with exit 0** — `shasum` and `dd` both produced
  the empty-string hash and no error, while `stat` still reported the original size. A check that
  only stats sizes sees nothing wrong.
- `kopia restore` on a file in that pack failed after 10 retries: `failed to get blob … :
  resource deadlock avoided`. It failed loudly, which is the good case; the silent zero-byte read
  is the dangerous one.
- `brctl download` brings it back, byte-identical. It is a **request**, not a completion: poll
  `fileproviderctl evaluate <file>` until `isDownloaded = 1`.

So classify the store's files against `isDownloaded` in the same pass that checks whether they
uploaded, ask each evicted file back before the backup reads the store, and put what remains into
the run's status line — a store with evicted files must not be reported as restorable. On macOS,
"Optimize Mac Storage" (`defaults read com.apple.bird optimize-storage` = 1 here) means eviction
can happen without anyone asking, so "it has not happened yet" is not a defence.

**Put the repair in the job, cheap and bounded.** Reuse the pass that already checks whether files
uploaded and read both states from it, rather than scanning twice — one `fileproviderctl evaluate`
per store file cost 46–70 s over ~2.3 k files here. `brctl download` only asks, so retry a fixed
number of times (four passes, 30 s apart, about 2 min worst case) and then back up everything else,
recording what stayed evicted. Write the field even when it reads 0, and treat a missing field as
its own finding: a healed run and one that never checked must not look the same.

**Prove readability with an empty cache.** A restore can be served entirely from kopia's local
cache — 4.7 GB here — and then a broken store looks healthy. Point `KOPIA_CACHE_DIRECTORY` at a
fresh empty directory, restore one small file from the newest snapshot against the **existing**
config file, and compare its hash with the source. That is the only drill that involves the
off-site bytes at all. Two details decide whether it means anything:

- **Do not copy the config file to get a clean cache.** The repository password is read from the
  login Keychain under the original config's identity, so a copy prompts for it and fails without
  a terminal. The environment variable on the existing config is the whole mechanism.
- **Confirm the bytes came from the store.** Record the cold cache size before and after; it should
  grow by roughly the restored file's size. A flat cache means nothing was fetched.

**Prevention is the owner's setting; confirm it by reading it back.** The command line cannot
stop eviction — `brctl` here has only `download` and `evict`, and `brctl pin` answers "No such
operation". The setting that does stop it is System Settings → Apple Account → iCloud → iCloud
Drive → "Optimize Mac Storage", off; `defaults read com.apple.bird optimize-storage` reads `0`
once it is, and that read is the confirmation. Measured 2026-12-14: the Finder folder action
("保留下载", Keep Downloaded) left `fileproviderctl evaluate <folder>` at `isKeepDownloaded = 0`
on the folder and every parent, and printed no pin field at all, so do not report that click as
prevention without a read that changed. Keep the nightly repair either way — it closes the window
the setting alone cannot prove closed.

iCloud Drive's shell path is `~/Library/Mobile Documents/com~apple~CloudDocs`; Finder shows it as
iCloud Drive, and `~/Library` is hidden there, so reach it with ⇧⌘G and a pasted path.

## 8. A silent producer is worse than a failing one

Anything that generates what the backup then snapshots — commit bundles, archives of uncommitted
trees, exports, derived indexes — can stop running while the backup job keeps exiting 0 over
yesterday's files. Each producer needs a one-line last-run record of its own (timestamp, counts,
failures) and a check that treats a bad record as a problem: file missing, line unreadable,
timestamp past the freshness limit, failure count non-zero.

- **Fail closed on a missing field.** A check that silently accepts an absent field reports health
  for exactly the producer that stopped reporting it.
- **Test the check, not only the happy path.** Feed it fresh, stale, failed, missing, empty and
  garbage records before trusting it. In bash, also prove the counter can move at all: a counter
  incremented inside `producer | while …` is lost in the subshell, so the line always says
  `failed=0`; feed the loop with `while … done < <(producer)` and make one item fail once on purpose.
- **Keep the run going when a producer fails:** count it, write it into the run's record, and
  snapshot what is there. Aborting trades a stale copy of one item for no copy of anything.

## Standing traps

- **kopia's `files.maxFileSize` drops a file without saying so, and the snapshot still reports success.**
  This repository's global policy sets it to 200 MiB (209715200 B). On 2026-12-16 a 405 MB worktree archive
  was written, skipped by kopia, and the run reported `failed=0` with the snapshot only 8.7 MB larger than the
  day before. The lesson is not the number: one bulk file (a narration WAV, a rendered MP4) inside a worktree
  can knock that worktree's **entire** archive out of the backup, source changes included. Two layers now stand
  against it, and both read the cap from `kopia policy show --global --json` (`.files.maxFileSize`) rather than
  copying it: `worktree-snapshots.sh` budgets each archive — smallest files first, so source survives and bulk
  media is what gets dropped, with an 8 MB reserve for tar's own headers and every dropped path listed in
  `<archive>.skipped.txt` — and `daily_health_check.py` reports any archive in the day's manifest that still
  exceeds the cap. Verified 2026-12-16: the same worktree went from a 405 MB archive kopia discarded to a 145 MB
  one it stores, with 3 files of 444 MB recorded as skipped.

- **`du -sh` and `du -sh -A` are different sizes, and `hermes doctor` reports the second.** On this host the
  pnpm store read 1.8 GB from `du -sh` (disk blocks) and 1.4 GB from `du -A` (apparent size) at the same
  moment, because it is 166,737 small files. Comparing one tool's figure with another's across two days
  turns a measurement difference into a growth trend — which happened here on 2026-12-15 and was corrected
  in the retrospective. Read both, or re-read the same tool, before claiming a change. On a directory of a
  hundred thousand small files, `du` is the measurement to make: a per-file `find -exec stat`
  over the tree ran past ten minutes and answered nothing the two `du` figures had not.

- **iCloud Drive's `Documents` entry is a symlink to `~/Documents`.** Confirmed 2026-12-14:
  `~/Library/Mobile Documents/com~apple~CloudDocs/Documents` is a symlink to `/Users/<user>/Documents`,
  and the two report different inodes. A path shown as `~/Documents/...` by `brctl monitor` and one
  shown as a CloudDocs path are therefore the same file; check with `ls -ld` before concluding that
  work was done in the wrong place.
- **Separate "this backup won't upload" from "iCloud won't upload".** Write a six-byte file into
  the iCloud Drive root, watch `fileproviderctl evaluate <file>` for `isUploaded` for 100 s, then
  delete it. On 2026-12-14 that probe never uploaded while 105 kopia packs (384 MB) sat unsent:
  the whole pipeline was stalled, so nothing about the backup's size, permissions or content was
  the cause. Restarting `bird` did not fix it and neither did restarting the File Provider
  extension (`com.apple.CloudDocs.iCloudDriveFileProvider`); moving the queue's one failing item
  out of sync did not either, and the queue kept reporting its `ul-error` count unchanged. Treat a
  stalled pipeline as an account-level fault. `brctl monitor` names the real cause if you let it
  run for a minute: on 2026-12-14 every item reported `NSFileProviderErrorDomain -2005` (transient)
  wrapping `BRCloudDocsErrorDomain 17` wrapping `CKErrorDomain 1` with the description "Can't
  acquire zone lock, failing the request" (`CKInternalErrorDomain: 1000`). That is a lock on
  Apple's side of the record zone, so no local restart touches it — not `bird`, not the File
  Provider extension, and not a reboot. The client keeps retrying as a transient error, so the
  honest report is that the off-site copy waits on Apple and the local one is intact; forcing a
  new zone (sign out of iCloud and back in) is the only local lever, and it costs a full resync.

- **Restarting iCloud sync needs two commands, not one.** `launchctl kickstart -k gui/<uid>/com.apple.bird`
  is refused with `150: Operation not permitted while System Integrity Protection is engaged`.
  `killall bird` succeeds because the daemon runs as the user (uid 501), but launchd does not
  start it again on its own: 60 s later `pgrep -x bird` was still empty and `launchctl print`
  showed `state = not running`. `launchctl start com.apple.bird` brings it back. Check the pid
  after each step; with no `bird`, iCloud Drive syncs nothing while every other reading still
  looks normal.

- **Restore to a name that is not an archive suffix.** `kopia restore <entry> <target>` treats a
  target ending in `.tar`, `.tar.gz` or `.zip` as "write an archive of the restored tree" and
  produces a wrapper around the bytes instead of the bytes. Restoring a file named
  `x.tar.gz` to a target called `x.tar.gz` therefore yields a few hundred bytes more and a
  different hash, which reads as corruption. Restore to `x.bin` and compare: measured
  2026-12-14, three archives matched byte for byte that way and none did under the suffixed name.

- **Timestamps may be UTC.** A listing that shows no snapshot "today" often means
the field is UTC while you filtered on local date; convert before concluding a
backup is missing.
- **Symlinks are stored as links.** Tools that archive symlinks faithfully do not
carry the content behind them, so a directory-linked skill or config library has
its target outside the backup. Check the real paths a symlink points to.
- **A snapshot's file count moving between runs** is normal (state files churn);
it is not evidence of a gap, and its absence is not evidence of coverage.
- **Never treat a second copy in the same trust domain** (same disk, same
cloud account, same unverified sync) as off-site protection.

Kopia specifics — repository config, UTC start times, policy ignore rules, the
restore and listing commands — are in `references/kopia-repository.md`.
