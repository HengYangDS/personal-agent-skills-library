---
name: planning-with-files
description: "Use when a multi-session task needs a persistent file-based plan and no existing repository, goal, or task ledger owns progress. Do not create a second ledger for OpenSpec, ETHOS, or another established workflow."
license: MIT
allowed-tools: "Read Write Edit Bash Glob Grep"
metadata:
  version: "3.21.0"
  host_adaptation: "codex-no-hooks"
---

# Planning with Files

Use persistent Markdown files as task memory only when the project has no
authoritative progress ledger already. This Codex adaptation does not install
or run lifecycle hooks. The bundled hook and injection scripts are retained as
publisher files but are not part of this host workflow.

## First: select the progress owner

Read the repository's current instructions and existing task state first. If
OpenSpec `tasks.md`, an ETHOS work lane, Codex goal state, or another maintained
ledger owns progress, update that owner instead of creating these files.

When this package is the selected owner, pin the exact project root and plan
identifier before resuming. Run `scripts/resolve-plan-dir.sh --check-ambiguity`
first: `PWF_PLAN_AMBIGUOUS_V1` means stop and select an
explicit `PLAN_ID`; empty output means only that no ambiguity was reported.
Then run `scripts/resolve-plan-dir.sh` without that flag to obtain the exact
plan directory, and read its `task_plan.md`, `progress.md`, and `findings.md`.
If a selector is rejected or the directory is empty, do not fall back to a
different plan. For parallel tasks, use separate worktrees or explicit
`PLAN_ID` values; one orchestrator owns a shared plan.

The publisher's `session-catchup.py` can read local agent session records.
Do not run it merely because this Skill was selected. Use `--metadata` or
`--replay` only when the user explicitly asks for that same-project recovery;
inspect the exact input scope and retain no transcript excerpts by default.

Do not execute `scripts/skill-hook.sh`, `inject-plan.*`, or `gate-stop.sh` in
this host adaptation. They belong to the publisher's hook-driven mode, which
has not been admitted for this Codex consumer.

## Important: Where Files Go

- **Templates** are in `~/.codex/skills/planning-with-files/templates/`
- **Your planning files** go in **your project directory**

| Location | What Goes There |
|----------|-----------------|
| Skill directory (`~/.codex/skills/planning-with-files/`) | Templates, scripts, reference docs |
| Selected task directory in your project | `task_plan.md`, `findings.md`, `progress.md` |

## Quick Start

When a persistent file plan is actually needed:

1. **Resolve or initialize the task directory.** Reuse an existing exact plan. For a new plan, inventory the project root and proposed `.planning/` target, review `scripts/init-session.sh --help`, and run `scripts/init-session.sh "Task Name"` only after confirming it will not create a second ledger. Do not use `--autonomous` or `--gated` in this adaptation.
2. **Create missing planning files only.** Use the bundled templates, preserve unrelated files, and record the chosen `PLAN_ID` for resumption.
3. **Re-read the selected plan before decisions.** Update it after meaningful phase transitions and verify affected files after writes.
4. **Assign one plan owner.** Workers report through their own ledgers or assigned files; they do not rewrite the shared planning files.

> **Note:** Planning files go in your project root, not the skill installation folder.

## The Core Pattern

```
Context Window = RAM (volatile, limited)
Filesystem = Disk (persistent, unlimited)

→ Anything important gets written to disk.
```

## File Purposes

| File | Purpose | When to Update |
|------|---------|----------------|
| `task_plan.md` | Phases, progress, decisions | After a verified phase change |
| `findings.md` | Evidence and discoveries needed later | When a material finding would otherwise be lost |
| `progress.md` | Session handoff and test results | At a useful checkpoint or handoff |

## Critical Rules

### 1. Keep one progress ledger
Use these files only when no project or user-selected ledger already owns the task. A complex task does not, by itself, authorize a second `task_plan.md`.

### 2. Capture material findings before context loss
Record decisions, exact evidence, and unresolved gaps at meaningful checkpoints. Do not create file churn after an arbitrary number of reads.

### 3. Read Before Decide
Before major decisions, read the plan file. This keeps goals in your attention window.

### 4. Update After Act
After completing a meaningful phase:
- Mark phase status: `in_progress` → `complete`
- Record material failures and their next diagnostic check
- Note files created/modified

### 5. Preserve actionable failure evidence
Record errors that change the next action. Do not copy credentials, transcript content, or incidental command noise into the plan.

```markdown
## Errors Encountered
| Error | Attempt | Resolution |
|-------|---------|------------|
| FileNotFoundError | 1 | Created default config |
| API timeout | 1 | Verify the caller deadline and transport before retrying |
```

### 6. Never Repeat Failures
```
if action_failed:
    next_action != same_action
```
Track the failed boundary and change the hypothesis before retrying. After
two failures at the same boundary, recheck the owning tool and task model.
Ask the user only when a decision or information they own is genuinely needed.

## Read vs Write Decision Matrix

| Situation | Action | Reason |
|-----------|--------|--------|
| Just wrote a file | Verify the affected output | Context is not readback evidence |
| Viewed image/PDF | Record decisive observations when needed | Preserve findings before context loss |
| Browser returned data | Record sources and material findings | Search snippets are not source proof |
| Starting new phase | Read plan/findings | Re-orient if context stale |
| Error occurred | Read relevant file | Need current state to fix |
| Resuming after gap | Read all planning files | Recover state |

## The 5-Question Reboot Test

If you can answer these, your context management is solid:

| Question | Answer Source |
|----------|---------------|
| Where am I? | Current phase in task_plan.md |
| Where am I going? | Remaining phases |
| What's the goal? | Goal statement in plan |
| What have I learned? | findings.md |
| What have I done? | progress.md |

## When to Use This Pattern

**Use for:**
- Multi-session work requiring a persistent, user-visible file plan when no other ledger exists
- Research or implementation that must resume from recorded evidence and checkpoints

**Skip for:**
- Simple questions
- Single-file edits
- Quick lookups
- Tasks already governed by an existing repository, goal, or user-selected ledger

## Templates

Copy these templates to start:

- [templates/task_plan.md](templates/task_plan.md) — Phase tracking
- [templates/findings.md](templates/findings.md) — Research storage
- [templates/progress.md](templates/progress.md) — Session logging

## Scripts

Helper scripts for automation:

- `scripts/init-session.sh` — Initialize a new plan only after exact-target preflight; never use autonomous or gated mode here
- `scripts/check-complete.sh` — Advisory check for the selected plan, not an authority to block task completion
- `scripts/session-catchup.py` — Optional same-project session-record aggregation or bounded replay only on explicit request

### List saved plans

To find a task before resuming it, run `sh "<skill-dir>/scripts/set-active-plan.sh" --list` or, in Windows PowerShell, `& "<skill-dir>/scripts/set-active-plan.ps1" -List`. Replace `<skill-dir>` with this installed skill directory and keep your current directory at the project root.

This read-only command lists named plans and phase progress under the current directory's `.planning/`. `[active]` marks the shared default pointer; it does not bind a session. Concurrent tasks still require each host's `PLAN_ID` or separate worktrees.

## Advanced Topics

- **Manus Principles:** See [references/reference.md](references/reference.md)
- **Real Examples:** See [references/examples.md](references/examples.md)

## Anti-Patterns

| Don't | Do Instead |
|-------|------------|
| Create a second task ledger | Reuse the existing progress owner |
| State goals once and forget | Re-read plan before decisions |
| Hide material failures and retry silently | Record the failed boundary and next check |
| Stuff everything in context | Store large content in files |
| Start a long task without durable state | Select the existing ledger or create one after preflight |
| Repeat failed actions | Track attempts, mutate approach |
| Create files in skill directory | Create files in your project |
