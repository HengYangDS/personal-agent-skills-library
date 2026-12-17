# Kopia Repository Checks

Observed on a macOS install with `kopia` from Homebrew and a repository in an
iCloud Drive folder. Flags move between versions — confirm any verb with
`kopia <verb> --help` before relying on it.

Set `KOPIA_CHECK_FOR_UPDATES=false` in any script so a check never blocks on a
network update.

## Where the repository is

The config file (default `~/.config/kopia/repository.config`) is the authority on
storage location; resolve it from the config rather than from a remembered path,
because the password lives in the login Keychain and the storage path can move
independently of it. `kopia --config-file=<cfg> repository status` is the
read-only confirmation.

```bash
kopia --config-file="$HOME/.config/kopia/repository.config" repository status
```

## Is a scheduled run healthy

Keep the schedule's own record beside the repository state, not in the scheduler:
a status file with the run time, the source count and whether the previous
snapshot's upload left the machine, plus a last-run line a health check can read.
A launchd agent or cron entry tells you it is scheduled; only this file tells you
what it did.

## What the last snapshot captured

```bash
kopia --config-file="$CFG" snapshot list <path> --all --json
```

- `startTime` is **UTC**. A run that happened at 03:19 local time appears under
the previous local date — convert before concluding a day is missing.
- `--all` includes snapshots of every source root; count the roots for one run
  time and compare with the declared source list (see the coverage rule in
  `SKILL.md`).
- Listing a snapshot's contents needs the root entry id from that JSON:
  `kopia ls <rootEntry.obj>` prints the top level. Use it to prove a specific
  file is inside before saying it is backed up.

## Ignore rules that silently exclude files

```bash
kopia --config-file="$CFG" policy show --global
```

A stock global policy carries `Ignore cache directories: true` and ignore rules
such as `*.log`, `*.pyc`, `.DS_Store`, `.mypy_cache`, `.pytest_cache`,
`.ruff_cache`, `.venv`, `__pycache__`, `node_modules`, and reads `.kopiaignore`
files. Anything you *generate* as evidence (a run log, a build output) may
therefore not be in the snapshot at all — keep the durable artefact in a form the
policy keeps, or say it is not captured.

A directory you add to the sources and later inspect can also fail to appear
because it holds only excluded entries; check with `ls` on the snapshot rather
than assuming.

## A file larger than `files.maxFileSize` is dropped, silently

```bash
kopia --config-file="$CFG" policy show --global --json | jq '.files.maxFileSize'
```

The text rendering rounds it (`Ignore files above: 209.7 MB`); the JSON gives exact bytes
(`209715200`, 200 MiB). Read the JSON when comparing against a real file, and read it from the
policy rather than copying the number into a script. The run still reports success and the file
is simply not in the snapshot. One oversized member takes a whole archive out of the backup, so a
producer budgets each archive against the cap, smallest files first, and records what it dropped;
see `SKILL.md` Standing traps and `git-history-backup`.

## Restore drill

```bash
kopia --config-file="$CFG" snapshot restore <path>@<snapshot-id> <scratch-dir>
```

Take the snapshot's `startTime` from the same JSON listing and compare only files
older than it — see the cut-at-start-time procedure in `SKILL.md` §4. Record
file/directory/symlink counts from the restore and from the listing; they must
agree before hashing.

To restore one file or one sub-directory instead of the whole snapshot, make the source
`<rootEntry.obj>/<relative-path>` and give the target its own path — the sub-path belongs
to the source argument, and `restore` takes no `--path` flag (`unknown long flag
'--path'`):

```bash
kopia --config-file="$CFG" restore <rootEntry.obj>/<file> "$scratch/<file>"
```

Hash that one restored file against the live one before attempting a wider drill: it
answers "is this snapshot usable" in seconds, where a full-tree restore costs minutes and
buries the answer in a long diff.

## A source that is derived from other state

When the thing worth protecting is an extract — bundles of local-only commits, an
exported database, a rendered report — regenerate it at the start of the backup job,
before the snapshot reads it. A derived directory written after the snapshot, or only when
someone remembers, backs up the previous state while every run still reports success.

Two consequences for the coverage count:

- **Comment lines in the source list.** Several consumers read that list. Keep comments
  starting in column one with `#` and make each consumer skip them; a consumer that counts
  lines rather than parsed paths reports a permanent off-by-N that looks like a gap.
- **Adding a source moves the invariant.** The declared-and-existing path count the health
  check compares against the snapshot count changes with it. After adding one, re-read both
  numbers from the same run before trusting the check again.

Run the job once by hand after changing it, rather than waiting for the schedule: it is the
only cheap way to see the new source counted, off-site, and restorable in one pass.

## Retention and space

`snapshot list` plus the global policy's retention block answer what history
survives. A GC report distinguishes unused content from in-use content; the in-use
figure is the real size, and the unused figure is what a maintenance pass would
reclaim — quote both, and do not reclaim anything while a scheduled run may be
writing.
