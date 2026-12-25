# Local Install Maintenance (source / PM-managed installs)

Upkeep of an existing Hermes install: which Python actually runs, safe updates,
doctor findings that are not actions, disk cleanup, and a read-only daily
health check. Verify every claim with a real command before reporting it —
a plausible "latest version" or "job created" that was never re-read is the
common failure here.

## 1. Locate the runtime before touching dependencies

1. Follow the launcher, not the repo: `~/.local/bin/hermes` (shim) →
   `~/.hermes/hermes-agent/.hermes/bin/hermes` → a PM-managed venv under
   `~/.hermes/installs/<install-id>/environments/<env-id>/venv`.
2. Confirm against the live process: `lsof -p <hermes-pid> | grep site-packages`.
   Or ask PM with the runtime python:
   `python -c 'from pm.environments import selected_venv, base_venv; print(selected_venv(), base_venv())'`.
3. Repo-local `venv/` / `.venv/` are not what the app loads (`.venv` is usually
   the test env). pip operations there change nothing at runtime, and
   `pip install -U hermes-agent` from PyPI pulls an unrelated old distribution.
4. Compatibility check: `uv pip check --python <runtime-python>`.
5. Never pip-install/upgrade into the runtime env. Pinned deps (e.g. pydantic /
   pydantic-core move as a pair) change only when upstream bumps the pin and
   `hermes update` lands it; check `git show origin/main:pyproject.toml` to see
   whether upstream moved.

## 2. Before `hermes update` on a source checkout

- `git -C ~/.hermes/hermes-agent status --porcelain`,
  `git cherry -v origin/main`, `git branch --contains <sha>` — every local
  commit not upstream must sit on a named branch (ideally an upstream PR)
  first, because update moves the checkout to the channel ref.
- `hermes update --check` is read-only and safe to run anytime.
- Foreign untracked dirs in the checkout (tool indexes like `.repowise/`):
  add to `.git/info/exclude`, not `.gitignore` — keeps upstream source clean.
- The checkout is a partial clone (`remote.origin.partialclonefilter =
  blob:none`). Commands that read old blobs — `git log -S` / `-G`,
  `git show <old-rev>:<path>`, `git diff` between old commits — fetch them
  from origin on demand; one `git log -S` on 2026-12-19 pulled a 1.35 GB
  pack. In a read-only check run them with `GIT_NO_LAZY_FETCH=1` so they
  fail instead of downloading, or use `git log --name-only` / `--raw` /
  `git rev-list`, which need no blob content. Packs a check does fetch this
  way belong to the clone; do not report or delete them as update residue.

## 3. Doctor findings that are not actions

- **"Stale channel record … safe to delete `update.installs.<id>`"** — on
  source installs this can name the install currently running. Compare `<id>`
  with the runtime venv path from §1; if it matches, it is a false positive.
  Never delete it.
- **`tts (system dependency not met)` only under cron** — cron runs with
  `HERMES_DISABLE_LAZY_INSTALLS=1`, so lazily installed deps (edge-tts) look
  missing. Not a real gap for interactive use.
- Missing API keys / OAuth / unconfigured messaging platforms / optional
  toolset deps are expected on a keyless local setup — accept them in a
  baseline rather than "fixing" them.
- **`hermes doctor` enumerates every toolset, enabled or not**; the interactive
  startup banner is what filters by the enabled set (`filter_to_enabled_toolsets`).
  So `hermes tools disable X` silences the banner line and leaves the doctor line —
  and its `⚠ (missing KEY)` line — in place. A surviving doctor line is never
  evidence that the disable failed; confirm with `hermes tools list`.
- **`hermes tools disable/enable` rewrites the platform's whole toolset list**,
  rebuilt from what is installed, so npm-installed plugin toolsets that were not
  listed before can appear enabled. Re-read `hermes config get
  platform_toolsets.cli` and `hermes tools list` afterwards and report every
  addition the user did not ask for.
- Never run `hermes doctor --fix` unattended; it mutates state.
- Parse doctor output with `NO_COLOR=1 TERM=dumb` and still strip ANSI.

## 4. Disk cleanup

- **Interrupted model downloads** (`~/.hermes/cache/partials/`) — decide
  alive-or-residue with §4.1 before deleting anything, then reclaim with the
  locked GC using the runtime python:
  ```python
  from pm.paths import partials_root
  from pm.download_state import collect_partials
  collect_partials(partials_root())
  ```
  It skips files whose lock under `partials/.locks/` is held and reclaims
  partials with no writes for roughly six hours, so an abandoned transfer
  reaches a terminal state on its own instead of hanging in the cache.
- **Unused envs / dirs**: `lsof -D` shows no handles, and grep
  launchers, shims and IDE configs for references, then `trash <dir>`
  (recoverable) — not `rm`.
- **`~/.hermes/state-snapshots/`**: keep the pre-cutover snapshot of the
  current version until that version is verified stable; prune the rest only
  after that.

### 4.1 A partial download: alive or residue?

A `.part` under `partials/` is a `<sha256(url)>.part` + `.ranges` sidecar pair,
written by `pm/downloader.py` over several concurrent range connections. Answer
four questions in this order; each one has a cheap command.

1. **Who holds it.** `lsof -p <pid> -a -i` for ESTABLISHED sockets, and
   `lsof <file>` for the writer's FDs. An open descriptor alone proves nothing —
   a handle outlives a dead transfer. Only a socket plus advancing data does.
2. **Is data growing.** Take two samples at least 60 s apart of
   `stat -f '%b'` (512-byte blocks — actual allocation) and the `.ranges` sum.
   A window of a few seconds is worthless here: chunk boundaries, rate limits
   and retry backoff all produce zero-progress gaps that look identical to a
   freeze. Expect 1–4× speed swings on one transfer, including full stalls.
3. **How far along.** `sum(b - a for a, b in ranges) / total`, never the file
   size — a `.part` is preallocated flat, so `ls` and its apparent size report
   100% from the first byte and `du` reports the last checkpoint, not progress.
   Quote the fraction this formula gives; a size-derived percentage is wrong
   and the user can catch it.
4. **What it is.** GGUF magic `GGUF` then the kv block yields
   `general.architecture`, quantization and `split.no`/`split.count`. Resolve
   the destination from
   `$HERMES_HOME/hermes-agent/hermes_cli/local_runtime/catalog.json`
   (`models[].variants[].files[]` carries `path` and `size_bytes`). Compare
   every on-disk shard against its declared `size_bytes`: split models
   legitimately ship a first shard of a few MB (a metadata stub), so a tiny
   first part is complete, not junk — `local_models.py` says so in a comment
   at the split-completeness check.

Then dispose of it:

- **Never `rm` a `.part` that a live writer holds.** The inode survives the
  unlink, the process keeps streaming the remaining gigabytes into an unnamed
  file, and the space is not freed until it exits and fails.
- **Stop it through the owning surface**, not the filesystem: the
  `local_models` download jobs expose pause/cancel, and pause keeps the durable
  ranges so a later attempt resumes instead of restarting.
- **Pause is not always reachable.** If `pause` reports success but the job stays
  `status: running` with `pause_requested: true` and `done_bytes` frozen, and
  `resume` answers `{"ok":true,"resumed":false}`, the transfer's worker thread
  is wedged in a timeout-free socket read and no in-process control can
  interrupt it. Recovery is a runtime restart plus a re-trigger — procedure in
  `references/local-model-runtime.md` §3. Do not repeat pause/resume hoping it
  takes effect on a later poll.
- **Do not present "complete it" or "delete it" as one action.** Finish-time is
  the sum of every missing shard at the measured rate; state that cost, name
  whether the model is referenced by anything on this machine (config, running
  server, catalog pick), and default to the reversible side — leave it running —
  when the user has not answered. Report whole-model progress, not the one
  shard's percentage.

## 5. Read-only daily health check (no-agent cron)

Design (user-approved default): read-only, no `--fix`, no LLM, local delivery,
silent unless something is new relative to an accepted baseline.

1. Script at `~/.hermes/scripts/<name>.py` (cron `--script` resolves there).
   Checks: `hermes doctor`, `hermes pm doctor`, `uv pip check` on the runtime
   python, free disk ≥ a threshold.
2. Normalize warning lines; diff against `<name>.accepted.txt` beside the
   script (one accepted line each, `#` comments saying why). Print nothing when
   there are no new findings. Match a whole line **only** when its text is
   stable: an accepted line that embeds a size, a count or a duration rewrites
   itself on the next run and can never match again — accept those by a stable
   prefix matched as a substring of the item, so one drifting value cannot
   silence its neighbours either.
   - Exact whole-line matching only works for stable lines. A finding that
     embeds a value the command recomputes on every run (a byte size, an
     elapsed `ms`, a package count) can never match its own baseline and
     reports forever. Give the baseline one prefix rule for those: a line
     written `<command>: <text>` is a substring acceptance tested against that
     command's per-item lines, matched individually so an unrelated failure
     from the same command still surfaces. Parse the baseline once into both
     shapes instead of reading the file per check. `hermes doctor: <text>`
     anchors at the start of the warning, so a drift value cannot widen it into
     a neighbouring line.
3. Test both paths before scheduling: the real baseline (must be silent) and
   the baseline minus one line (must report it). For a check with a prefix
   rule, test three: the accepted item stays silent, a second item from the
   same command still reports, and a missing or unreadable baseline degrades to
   reporting rather than crashing.
4. Create:
   `hermes cron create "0 9 * * *" --name daily-health-check --script <name>.py --no-agent --deliver local`
5. Verify: `hermes cron list` shows the id; `hermes cron run <id>`; read
   `last_status`, `failure_streak`, `next_run_at` in `~/.hermes/cron/jobs.json`
   and the newest file in `~/.hermes/cron/output/<id>/`. Run it under cron at
   least once — the cron env differs (see §3) and surfaces lines the
   interactive run does not; add genuine env-only false positives to the
   baseline with a comment.
6. A script that prints findings but exits 0 still records `ok`, so the ledger
   shows green while findings sit open. Exit non-zero only when "the check ran
   and found something" should read as a failed job — Hermes then wraps the
   output as `Script exited with code N` plus stdout, changing the delivered
   text (`cron/scheduler_script.py`). Findings are not failures of the check;
   ask which reading the user wants instead of choosing silently.
7. Delivery decides whether anyone is reached. `--deliver local` only writes
   `~/.hermes/cron/output/<id>/`, and `hermes cron runs <id>` books the run as
   suppressed (`nothing sent`): a finding nobody opens that file for is not
   reported. `inbox` is refused for `--no-agent` jobs by design
   (`cron/inbox.py::script_job_error` — a script fire writes no run session to
   file), so the reachable targets are a messaging platform target or `origin`.
   Check the reaches-nobody state before telling the user alerts are handled, and read
   `hermes cron runs <id> --limit 3` plus the last few outputs: findings that repeat
   every day mean the baseline has drifted and a new one will be buried — say so and
   offer to triage the backlog rather than reporting a clean bill.
8. Assert the invariants of what the job watches, from that thing's own config,
   not only whether it crashed: a backup job's snapshot count against its
   declared-and-existing source list (catches a source silently commented out
   or moved), the age of its last successful run, and whether its output reached
   the off-site store. A counter that only trips at zero misses every
   intermediate loss — and the loss of coverage is exactly what stays silent.
   Then prove the status line it reads can carry a non-zero counter at all. In
   bash a counter incremented inside `producer | while …` is lost, because the
   `while` runs in a subshell: the script writes `failed=0` however many items
   failed, and the branch watching `failed≠0` is dead for good. Feed the loop by
   process substitution instead — `while … done < <(producer)` — and make one
   item fail on purpose once to watch the counter move. A gate that cannot fire
   reads exactly like a clean machine.
9. `hermes doctor` dominates the runtime (tens of seconds against seconds for
   the rest). Time the components before attributing a slow run to new code.
10. Regenerate the baseline after an upgrade changes doctor wording.
11. Adding a check: a function returning problem strings, its input path taken
   from an env var so it can be redirected. Prove every branch from a scratch
   probe that loads the script with `importlib` and feeds each case (healthy,
   stale, failed, empty, unreadable, missing), then delete the probe. Finally
   run the whole script with the cron job's interpreter and diff its output
   against the newest cron output: identical apart from the new check proves
   the change added no noise.

Scheduler hosting and catch-up rules: `references/background-systems.md` (Cron).

## 5.1 Host backup readings for a health review

Check every backup owner before saying the host has or lacks a backup: Time
Machine, APFS local snapshots (`tmutil listlocalsnapshots /` and
`diskutil apfs listSnapshots /System/Volumes/Data`), and third-party tools
(`command -v kopia restic borg`, backup apps, their LaunchAgents). For a tool,
read its own status file and snapshot list, then its source list to state what
is NOT covered. kopia with a custom config reports "repository is not
connected" when run bare; pass the `--config-file` its backup script uses.

- Read `tmutil destinationinfo` first. With no destination,
  `tmutil latestbackup` still prints "Failed to mount backup destination …
  Code=17" because its mount stage runs with nothing to mount; it is not a disk
  fault. "No machine directory found for host" from `listbackups` /
  `machinedirectory` means no destination backup ever existed.
- Judge `tmutil` by its text, never its exit code: `latestbackup` exits 0 while
  printing that failure, so a `$?` check reports a backup that does not exist.
- `/Library/Preferences/com.apple.TimeMachine.plist` refuses plutil/xxd/xattr
  under TCC even at mode 644; `defaults read
  /Library/Preferences/com.apple.TimeMachine` goes through cfprefsd and returns
  the full content, enough to rule out a stale destination entry.
- Before concluding "no Time Machine events", read the unified log's start date
  from `log stats`, then query
  `log show --predicate 'subsystem == "com.apple.TimeMachine"'`.
- Run `brew outdated` with `HOMEBREW_NO_AUTO_UPDATE=1`; otherwise auto-update
  chatter is printed and gets counted as outdated rows.

## 6. Verifying a deployed skill's lifecycle

Skills resolve through `$HERMES_HOME/skills/<name>`, and many of those entries are
symlinks into a shared library. Withdrawing a skill is removing its link, not deleting
the library copy. Probe with a throwaway skill so production skills and config never move:

1. Create `<scratch>/probe-<name>/SKILL.md` whose frontmatter `name:` matches the
directory, with a unique marker line; `ln -s` it into `$HERMES_HOME/skills/`.
2. `skill_view(<name>)` — cold read must return the marker.
3. Rewrite the file with a second marker and read again — the NEW text must come back. A
   stale body here means the loader caches, and every later check is meaningless.
4. `rm` the link and read again — must fail `not found`, not replay the old body.
5. Re-create the link and read again. A `status: unchanged` / `dedup: true` reply with no
   body is a claim about the previous read, **not** proof of a re-read. Change the content
   to a third marker and read once more; full text returning is what proves the restored
   path serves current disk content.
6. Clean up in the same batch: remove the link and the scratch dir, then confirm both are
   gone and the skills-dir entry count is back to baseline.

Scope the report: one profile, one session, the link layer only. A file edited in place
inside the shared library changes every consumer at once — do not test that casually.

## 7. Reviewing and applying the skill-approval queue

With `skills.write_approval` on, every `skill_manage` write lands in
`$HERMES_HOME/pending/skills/<id>.json` instead of the skill. Each file holds `id`,
`created_at`, `origin` (`background_review` or `assistant_tool`), `summary`, and
`payload.operations[]` — each operation carrying `action`, `name`, and either `content`
(SKILL.md) or `file_path` + `file_content` (a supporting file).

There is no CLI verb for it: `hermes --help` and `hermes skills --help` both lack one,
and `hermes skills` manages hub installs, not this queue. It is a human signature
surface (`/skills pending`). Applying an entry by hand means writing its operations
verbatim into the skill's existing directory and deleting that JSON; rejecting means
deleting the JSON. Do either only when the user has said so — it is their approval, not
maintenance. Find the existing directory first instead of building one from the name:
skills also live under a category (`skills/<category>/<name>/`), and a bare
`skills/<name>/` left over from an earlier layout will happily accept new files while the
loader keeps reading the categorized copy.

Read before you approve:

- **Group by topic, not by title.** `background_review` produces overlapping proposals
  for one subject within minutes, and two names differing by a word
  (`backup-and-restore-verification` / `backup-restore-verification`) are usually the
  same skill written twice. Keep one — and where each copy holds a rule the other lacks,
  merge the unique halves into a single skill and consume both entries. Approving one and
  discarding the other quietly drops whatever only that copy said. Compare against what is
  already installed before deciding: enumerate `$HERMES_HOME/skills/*/` and `*/*/` and read
  each `SKILL.md`'s `description:`. A `find -name SKILL.md -ipath '*<topic>*'` over that tree
  finds nothing — the entries are symlinks and `find` does not descend them.
- **Check the commands, not the prose.** A proposal written from an in-flight
  investigation can recommend the exact command that caused the damage it describes.
  Run its commands against the real environment before approving; a confident voice is
  not evidence.
- **Prefer the entry that ships its own `scripts/` and `references/`**, then retire any
  hand-rolled copy of the same script — one script, one owner.
- **Your own patches appear here too.** Patching any skill stages a new entry; do not
  read it as a competing proposal from someone else.
- **Two proposals sharing an anchor are versions, not additions.** Taking both replaces the
  same paragraph twice, and the visible result is one rule restated three times in a list
  that then ends `… 8, 9, 10, 8, 9`. Pick the latest per anchor, and require
  `text.count(old_string) == 1` before each replacement: 0 means an earlier edit in the same
  batch already consumed that anchor, and above 1 means the edit would land in a place the
  proposal never saw.

Applying one: `python3 scripts/apply-pending-skill.py <id> [--write]` does the mechanical
part — latest proposal per anchor, `old_string` must occur exactly once, dry run until
`--write`. Two rules it enforces that are easy to get wrong by hand:

- **Consume an entry only when all its operations applied.** Deleting every "selected" entry
  also deletes the refused proposal — the one a human still has to decide.
- **Apply `create` before the `write_file` that fills it.** A supporting file whose skill the
  same batch creates is not "nowhere to go"; run them in reading order and the pair fails.

A script that arrives inside a proposal is unproven until you exercise its branches — each
rule above was a data-loss defect in a version whose happy path worked. Build a throwaway
queue under scratch instead of using the live one: `--skills-root` and `--pending-root`
pointed at synthetic dirs, one entry per branch — a patch that applies, an anchor occurring
zero times, `create` plus its `write_file` in one entry, `create` onto an existing target, an
unknown skill, an unknown id, malformed JSON — and a mixed batch holding a corrupt entry
beside a good one. Assert on resulting state, not on printed labels: the refused entry still
on disk, the pre-existing file unchanged, the created files present, the good entry applied
anyway. Prove a dry run against disk (file content, new directories, entry count) rather
than trusting its own "dry run" line. Read exit codes from the command unpiped — `cmd | tail`
reports `tail`'s status, so a 0 flows through the exact failure under test. Delete the
sandbox in the same batch. Before any of that, syntax-check the extracted file —
`python3 -c "import ast; ast.parse(open(p).read())"` — pointed at the artifact itself; a
scanner handed `/dev/null` refuses it as "not a regular file".

Applying by hand instead: `mkdir -p` the skill directory only after confirming
it does not already exist, and extract exact bytes rather than retyping —
`jq -j '.payload.operations[0].content' <json> > <dir>/SKILL.md`, with `-j` so no extra
newline is appended; `chmod +x` anything under `scripts/`.

Resolve the target directory by searching for the *non-archived* one. `$HERMES_HOME/skills`
also holds `.archive/<name>/SKILL.md`, so a search that takes the first hit either reports a
supporting file missing that is present, or edits the archived copy while the loader keeps
reading the live skill; exclude any path with a hidden component. Acceptance is three
checks, not one — frontmatter `name:` equals the directory name (a mismatch makes the skill
invisible however complete the body is), `skill_view(name)` returns the body, and it lists
the `linked_files` you wrote. A skill applied this way joins `available_skills` only in the
next session — that catalog is built at session start, so say so rather than hunting for it
in the current one.

After a batch, re-read the sections you touched: restated bullets and a numbering restart that
follows a merge are the normal residue of stacking proposals that never saw each other. Fold the
repeats into one statement and renumber the list in the same pass — a count of applied
operations is not evidence that the section still reads as one text.

A long queue is itself a finding: patches for one skill sitting unreviewed for weeks
mean nobody has read them, and the oldest may contradict the current product. Report the
count and the oldest date with a recommendation instead of approving a batch wholesale.

This section is closed as of 2026-12-14: it holds what was learned applying proposals, and
`background_review` keeps generating more. Accept a new proposal here only when it would change
what the next session does — a different command, a rule that prevents a measured failure, a
fact that contradicts one above. A restatement of this workflow in fresh words, or a rule that
only repeats one already stated, is declined with this paragraph as the reason; the loop of
reviewing proposals about reviewing proposals costs a reading each and returns nothing.
