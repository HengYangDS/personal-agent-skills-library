# Notes that sat inside the bundled hermes-agent skill

Hermes' background review wrote these paragraphs into the bundled `hermes-agent` skill on this
host, inside four of its stock files. They moved here when that skill was restored to the
official 3.3.0 on 2026-12-16. The text is unchanged; each section names the stock file and
section it extended. Where the official documentation already covers a point, the section
says where.

## Cron (extends `references/background-systems.md`, "Cron (scheduled jobs)")

The official cron guide (`apps/docs/content/en/user-guide/features/cron.md`) covers delivery
targets, `nothing sent`, `failure_deliver` and the catch-up window; the lines below add what
this host learned about them.

- **No-agent script jobs:** `--script NAME` resolves under
  `~/.hermes/scripts/`; the script's stdout is the run output
  (`~/.hermes/cron/output/<id>/`). Scripts run with
  `HERMES_DISABLE_LAZY_INSTALLS=1`, so lazily installed deps look missing.
- **Delivery targets:** `local` writes the run under
  `~/.hermes/cron/output/<id>/` and reaches nobody — `hermes cron runs <id>`
  records `delivery=nothing sent` (state label `suppressed`). That is the
  target working as configured, not a delivery failure. `inbox` is **refused**
  for a `no_agent` job (`cron/inbox.py`): a script-only fire writes no run
  session for the Inbox to file, so every delivery would fail — give such a job
  a platform target instead. A platform target resolves through the plugin
  registry: it delivers when that plugin exposes a home channel with a chat id
  (`platforms.<name>.home_channel` in `config.yaml`), and `all` expands at fire
  time to exactly the platforms whose chat id resolves. Enumerate what resolves
  before choosing one, then prove delivery with one real fire: `hermes cron
edit <id> --deliver <target>`, `hermes cron run <id>`, and `hermes cron runs
<id> --limit 1` must read `delivery=delivered`.
- **`--failure-deliver`:** `local` suppresses failure notices while leaving run
  state visible in `hermes cron list`; omit it and failures follow `--deliver`.
- **Delivery targets:** `deliver` takes `origin`, `local`, `<platform>` or
  `<platform>:<chat_id>[:<thread>]`, `all`, `bot-chat[:profile]`, `room:<id>`
  and `inbox`.
- **`local` is save-only.** Output lands in `~/.hermes/cron/output/<id>/` and
  the run is booked `delivery=nothing sent`. A job that must alert a person
  cannot use it.
- **`all` resolves at fire time** to every plugin platform whose home channel
  chat_id resolves. A platform with no home channel configured is silently
  absent from the set, so enumerate the resolvers before relying on it.
- **`inbox` needs an agent run.** It files the fire's own run session, which a
  `no_agent` script job never creates, so Hermes refuses the target on such a
  job rather than failing on every fire. Reach a person through a platform
  target instead of turning a script job into an agent job.
- **Verify delivery separately from completion.** `hermes cron runs <id>`
  reports `delivery=delivered` or `delivery=nothing sent`; `delivery_outcome`
  in `~/.hermes/cron/executions.db` carries the same per attempt. Fire once
  with `hermes cron run <id>` and read that line.
- **Do not hand-instantiate a platform adapter to test a send.** Plugin
  platforms are not members of the `gateway.config.Platform` enum, and their
  adapters need the plugin on `sys.path` plus a constructed `PlatformConfig`,
  so a probe script fails at import or construction without touching routing.
  Edit `--deliver` and fire the job: that exercises the path production uses.
- **Who ticks:** the scheduler runs inside the desktop app or a running
  gateway. With neither running nothing fires; a missed run is caught up
  only within a short grace window, after which that occurrence is skipped.
- **Verify after create:** re-read with `hermes cron list` (or
  `jobs.json` under the active `$HERMES_HOME`) and `hermes cron run <id>`
  before reporting a job as scheduled — a returned id is not proof the
  job persisted.

## Approvals (extends `references/security-privacy.md`)

Each command that trips approval raises its own confirmation, and a confirmation
that goes unanswered leaves the command **not executed** — while it waits it can
also hit the prompt's own timeout and be dropped. So when a task needs several
similar mutations (approve a batch of records, disable several items), put them
in ONE shell command that loops, and let the user answer once: a
one-call-one-prompt chain turns a single unanswered prompt into a partial apply.
After a timeout, re-read the state to learn whether anything landed, report that
nothing did, and re-issue the same command after the user answers — do not retry
on your own initiative or reword it to slip past the gate.

## Toolsets (extends `SKILL.md` "Pitfalls" and `references/configuration.md`)

`local-maintenance.md` §3 states the doctor-versus-banner and whole-list rewrite rules too; the
lines below keep the configuration.md wording, which adds `known_builtin_toolsets`, and the
SKILL.md line, which adds when a request is itself the consent.

Enable/disable via `hermes tools` (interactive) or `hermes tools enable/disable NAME` (default `--platform cli`).
Disabling a toolset (e.g. one whose API key the owner does not have):

1. Read `hermes config get platform_toolsets.cli` and `hermes tools list` first; use the CLI, not a hand edit of config.yaml.
2. `hermes tools disable NAME`, then re-read both. The command rewrites the whole platform list and can append installed plugin toolsets that were not listed before; diff the list and report every addition, not only the removal.
3. `known_builtin_toolsets.<platform>` entries are a registry of seen toolsets, not enablement; a name left there is not a failed disable.
4. The startup "Some tools disabled (missing API keys)" banner lists only unavailable toolsets that are enabled, so it disappears from the next session. `hermes doctor` warns about every unavailable toolset whether enabled or not, so its line stays; do not report that as the disable failing, and keep it in any doctor-output baseline.

Disable or enable one with `hermes tools disable NAME` / `enable NAME`; `--platform` defaults to `cli`. The command rewrites `platform_toolsets.<platform>` as a whole list built from the merged view, so plugin-provided toolsets from already-installed plugins can appear in the same write. Report that side effect rather than accepting it silently, and do not undo it without asking.

Disabling a toolset whose credential is missing does clear it from the startup "Some tools disabled (missing API keys)" banner, because that banner filters to the session's enabled toolsets. `hermes doctor` does not filter: it prints a ⚠ row for every unavailable toolset whatever its enablement. The line staying in doctor is therefore not evidence the disable failed — read the enabled state from `hermes tools list`, and say where each warning does and does not appear.

- **Never hand-edit `config.yaml` for the user** — use `hermes config set KEY VAL`; a stray indent can corrupt the file and break the live gateway. Toolsets go through `hermes tools enable/disable NAME [--platform P]`, which rewrites that platform's enabled list as a whole and can leave newly registered plugin toolsets enabled that were not there before — diff `hermes tools list` before and after and report anything that changed beyond the request. A request that itself names the change is the consent: restate it in one line and run it rather than opening a question form for it.
