---
name: hermes-local-maintenance
description: Use when maintaining a local Hermes Agent install from any agent — finding the Python it really runs, a safe `hermes update`, doctor findings that are not actions, cleaning a partial model download, a read-only health-check cron, the local model runtime and gateway tickets, or applying the skill-approval queue. Complements the official `hermes-agent` skill; does not replace it.
compatibility: Needs a terminal on a host with Hermes Agent installed under `$HERMES_HOME` (default `~/.hermes`). Works from Hermes itself or from any other agent with shell access.
---

# Hermes local maintenance

Upkeep notes for an installed Hermes Agent, learned on this host and kept outside the official
skill so they survive its updates. For using, configuring and extending Hermes, load the official
`hermes-agent` skill first; it is the product's own reference. Every step here runs from a shell,
so any agent can follow it; where a step names a Hermes-only tool, its shell equivalent is given.

## Pick the reference

| Task                                                                                                                                                   | Read                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------- |
| Which venv runs, safe `hermes update`, doctor false positives, disk cleanup, a partial download alive or residue, read-only health-check cron, backups | `references/local-maintenance.md` §1–5.1              |
| Proving a deployed skill is live, and withdrawing it                                                                                                   | `references/local-maintenance.md` §6                  |
| Reviewing and applying the skill-approval queue (`$HERMES_HOME/pending/skills/`)                                                                       | `references/local-maintenance.md` §7, then the script |
| Local GGUF models: download, a job stuck at `running`, load, probe, eject, gateway API tickets                                                         | `references/local-model-runtime.md`                   |
| Cron delivery targets, batched approvals, `hermes tools disable` side effects                                                                          | `references/bundled-skill-notes.md`                   |
| Driving a desktop app with `computer_use`: state before clicks, coordinate space, foreground, symptoms                                                 | `references/computer-use-notes.md`                    |
| The user is away from the machine: QR or code handoff, cropping, freshness                                                                             | `references/macos-gui-remote-handoff.md`              |
| "Can you see X on this platform?": what a messaging adapter delivers or drops (Weixin)                                                                 | `references/gateway-inbound-capability.md`            |

## Outside Hermes

- `skill_view(name)` in §6 and §7 is Hermes' own read. From another agent, run
  `hermes -z 'Call skill_view for <name> and print the resolved path or the exact error.'`
  and read its one line.
- The queue's human surface is `/skills pending`, `/skills diff <id>`, `/skills approve <id>` and
  `/skills reject <id>` inside a Hermes session (official skills guide, "Gating agent skill
  writes"). `scripts/apply-pending-skill.py` is the shell path: dry run by default, `--write` to
  apply, `--skills-root` and `--pending-root` to point it at a scratch copy.

Approving a queue entry is the owner's decision, never maintenance. Verify every claim with a
real command before reporting it.
