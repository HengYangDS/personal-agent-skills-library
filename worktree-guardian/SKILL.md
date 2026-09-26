---
name: worktree-guardian
description: Use when working in git worktrees, multiple agent lanes, dirty repos, branch ownership boundaries, closeout readiness, or avoiding changes to another agent's work.
---

# Worktree Guardian

Protect lane ownership and avoid collateral changes.

## Workflow

1. Inspect current branch, worktree, dirty files, and remote/upstream state.
2. Classify changes as user-owned, current-task-owned, generated residue, or foreign lane.
3. Keep edits scoped to the active lane and user request.
4. Before closeout, verify tests, docs/proof expectations, publication policy, and remaining dirty state.
5. State exactly what is ready, blocked, or out of scope.

## Guardrails

- Never revert changes you did not make unless explicitly requested.
- Do not touch foreign active lanes without user approval.
- Do not equate local readiness with remote publication or hosted reachability.
