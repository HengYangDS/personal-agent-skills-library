---
name: weekly-local-ops-sweep
description: Use when reviewing local TSV or Markdown project state for overdue work, blockers, stale risks, pending decisions, or weekly planning.
---

# Weekly Local Ops Sweep

Review lightweight local operations without introducing a remote issue tracker.

## Workflow

1. Read tasks, decisions, risks, experiments, and learning queues from local files.
2. Surface overdue work, blocked work, missing acceptance evidence, stale risks, pending decisions, and experiments past their stop rule.
3. Always show four explicit buckets: `needs user decision`, `needs evidence`, `ready to run`, and `defer/drop`. Write `none` when a bucket has no supported item.
4. Update only local status files when asked; do not create SaaS projects or accounts.

## Output Shape

- Current focus
- Blockers
- Evidence gaps
- Decisions due
- Risks to review
- Next 3 actions
