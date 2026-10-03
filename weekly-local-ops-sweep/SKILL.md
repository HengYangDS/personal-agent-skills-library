---
name: weekly-local-ops-sweep
description: Use when reviewing local TSV or Markdown project state for overdue work, blockers, stale risks, pending decisions, or weekly planning.
---

# Weekly Local Ops Sweep

Run an on-demand, evidence-linked review of local task/project state. This package retains the complete MIT [Weekly Review and Planning](references/weekly-review-planning/weekly-review-planning.md) from NousResearch Hermes Agent stable `v2026.9.24`, commit `f97608f178d1ffeca59860195ab7da295f7c8e5f`, with its original notice. It is a same-task forward adaptation, not the old card's ancestry or a request to schedule a cron job.

## Set the source and review window

Read the full publisher procedure. Confirm timezone, completed-week/review period, next planning horizon, actual project/task owner, chosen local TSV/Markdown/issue/decision/risk/experiment stores and allowed writes. Use existing files; do not create a SaaS tracker, second ledger or calendar integration to perform a local review.

Preserve each source's declared authority and status grammar. A copied report, a file mtime or silence from an owner is not evidence of current completion. Resolve contradictory statuses against the actual owning store; if that authority is unclear, show the conflict rather than silently choose the most convenient record.

## Review complete local records

1. Read the selected task/project, decision, risk, experiment and learning records with their source paths/IDs. State which stores or dates were not covered. Do not broaden into private inbox/calendar/session searches without the exact requested scope.
2. For every active project identify desired outcome, next action, owner, due date, blocker, last meaningful evidence and source link. Flag missing next actions, contradictory/deduplicated records, missed commitments and stale evidence. Unknown owners/dates remain unknown; no invented urgency or deadlines.
3. Reconcile waiting items and promises using actual records. Flag who owes what and the permitted follow-up proposal. Do not treat no response as completion or send messages automatically.
4. Review open decisions, risks and experiments against their actual decision/stop/review conditions. Identify missing acceptance evidence and crossed stop rules without lowering the quality bar or marking an experiment successful from a status note alone.
5. Review calendar/capacity only when the chosen source is available and in scope. Otherwise mark capacity constraints unverified; do not create time blocks or fill every free hour from a task list alone.
6. Select a feasible small set of outcomes and next actions by consequence, deadline, dependency and effort. Explicitly name deferred/dropped proposals; carrying everything forward as high priority is not planning.

## Classify action readiness

Always include the four existing buckets, using `none` when no item is supported:

| Bucket | What belongs here |
| --- | --- |
| `needs user decision` | A real unresolved choice/authorization that changes the next action; include the options and consequence. |
| `needs evidence` | Missing or contradictory source/runtime/acceptance facts; state the exact evidence needed. |
| `ready to run` | A concrete permitted next step whose prerequisites and owning scope are established. |
| `defer/drop` | Work not justified or not feasible now; label deferral versus a proposed retirement and keep its evidence/re-entry condition. |

Keep readiness distinct from priority and lifecycle. A blocked dependency does not make unrelated permitted work blocked; a high-priority task is not ready when evidence or authority is missing.

## Output and approved updates

Return current focus, verified wins/completed commitments, overdue/at-risk work, waiting and blockers, evidence gaps, decisions due, risks/experiment stop conditions, the four buckets, next three supported actions and coverage/capacity limits. If fewer than three actions are justified, do not pad them.

Default to recommendations. Update only explicitly requested local status records using their native/project writer, preserving comments, unrelated rows, modes and ownership. Preview exact changes and rollback, then read every changed record back; no silent archive/delete/reschedule. Publisher calendar, email, Notion/Obsidian/Airtable and Automation Blueprint references are conditional sources, not required installs or effects.

## Completion boundary

Each flag/action traces to an actual selected record or a clearly marked evidence gap. The review horizon, source coverage, deferred work and permitted next actions are explicit. A review document is not proof that projects have been executed or closed. Keep existing evidence and foreign work; clean only exact disposable review outputs after verification. This Skill introduces no reminder, timer or recurring automation.
