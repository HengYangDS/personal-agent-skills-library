---
name: planning-with-files
description: "Use when a multi-session task needs a persistent file-based plan and no existing repository, goal, or task ledger owns progress. Do not create a second ledger for OpenSpec, ETHOS, or another established workflow."
license: MIT
allowed-tools: "Read Write Edit Bash Glob Grep"
metadata:
  version: "3.29.0"
  host_adaptation: "codex-no-hooks"
---

# Planning with Files

Use persistent Markdown files as task memory only when the project has no
authoritative progress ledger already. This Codex adaptation uses the Agent's native
file tools, without lifecycle hooks or a plan controller. Complete publisher
scripts and references remain available as source material; this host workflow
does not execute the Shell, PowerShell, hook or injection helpers.

## First: select the progress owner

Read the repository's current instructions and existing task state first. If
OpenSpec `tasks.md`, an ETHOS work lane, Codex goal state, or another maintained
ledger owns progress, update that owner instead of creating these files.

When this package is the selected owner, bind the exact project root and task
directory from the current request or existing task record. With the Agent's
native directory/read tools, enumerate `.planning/` without following an
outside link and inspect the selected `task_plan.md`, `progress.md`, and
`findings.md` completely. A shared `.active_plan` or newest directory does not
select another session's task. If multiple plans remain ambiguous, ask for
the intended task; an explicit missing or outside target is a gap, not a
fallback to a different plan. Keep the selected directory in the current task
context and preserve the shared pointer and other plans. Do not use
`resolve-plan-dir.*` or `set-active-plan.*` as a hidden controller.

The publisher's `session-catchup.py` can read local agent session records.
Do not run it merely because this Skill was selected. Use `--metadata` or
`--replay` only when the user explicitly asks for that same-project recovery;
inspect the exact input scope and retain no transcript excerpts by default.

The complete `skill-hook.*`, `inject-plan.*`, `gate-stop.sh`, attestation and
plan-doctor sources describe the publisher's hook-driven mode. They do not
create a host gate, install hooks, run automatic continuation or modify
another progress owner here.

## Important: Where Files Go

- **Templates** are in the `templates/` directory next to the currently loaded `SKILL.md`.
- **Planning files** belong to the exact selected project/task directory.

| Location | What Goes There |
|----------|-----------------|
| Currently loaded Skill directory | Complete templates, publisher scripts, reference docs |
| Selected task directory in your project | `task_plan.md`, `findings.md`, `progress.md` |

## Quick Start

When a persistent file plan is actually needed:

1. **Select the exact task directory.** Reuse the user-selected plan or its existing task binding. For a new plan, inspect the project root and proposed `.planning/<task>/` parent, source files and preserved siblings before creating anything. An existing OpenSpec/ETHOS/native goal ledger takes precedence.
2. **Create missing planning files natively.** Read the relevant complete bundled templates and use the Agent's native create/write tools for only the confirmed directory and missing files. Replace template placeholders with this task's real goal, phases, evidence and next action. Preserve existing files, `.active_plan` and every other task; read back full output. No initializer, attestation, Shell/PowerShell controller or automatic mode is needed.
3. **Keep the template's phase structure.** For a new plan, keep `### Phase N: Name` headings with one `**Status:** pending`, `**Status:** in_progress`, or `**Status:** complete` line per phase. Read back the filled plan before starting and after changing its phase structure. When resuming, preserve the existing plan's conventions and surface any ambiguity to its owner before changing them.
4. **Re-read the selected plan before decisions.** Update it after meaningful phase transitions and verify affected files after writes.
5. **Assign one plan owner.** Workers report through their own ledgers or assigned files; they do not rewrite the shared planning files.

> **Note:** Planning files go in the selected task directory inside your project, not the skill installation folder.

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

## Complete publisher helpers

The full original scripts are retained for source fidelity and separately
reviewed publisher behavior. This host workflow uses native file tools instead
of `init-session.*`, `resolve-plan-dir.*`, `set-active-plan.*`,
`check-complete.*`, `plan-doctor.sh`, `ledger-summary.sh`, attestation or hooks.
Do not translate them into another homemade controller. Native progress
updates and the task's actual acceptance evidence determine completion.

### Find an existing plan

Use the current Agent's native directory listing on the exact selected project
root and `.planning/`, then read each relevant `task_plan.md` completely.
Select by the user's intended task, not by modification time or a shared
active pointer. Preserve outside links without following them, unrelated files
and concurrent plans. On Windows the same workflow requires that consumer's
native file tools; no Bash/PowerShell installation or Windows execution claim
is implied.

The publisher's [plan inventory reference](references/plan-inventory.md)
documents the optional listing schema and archive/restore helpers for its own
runtime. Treat candidate paths and reported phase counts as discovery evidence.
Only archive or restore a named plan when the user asks for that specific move.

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
