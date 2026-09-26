---
name: ship-checklist
description: Use when closing out a change, release, PR, migration, or local workstation update and checking whether it is ready to hand off or publish.
---

# Ship Checklist

Close work with evidence, not vibes.

## Workflow

1. Identify the intended ship target: local handoff, PR, merge, release, plugin install, or workstation profile update.
2. Check current state: changed files, tests, docs/spec alignment, generated artifacts, sync targets, and known blockers.
3. Run the narrow verification commands needed for the target.
4. Confirm cleanup: temporary files, caches, stale generated output, and unrelated dirty work.
5. Report ready/not ready with evidence and remaining risk.

## Rules

- Do not claim synced without comparing both sides.
- Do not claim ready while required verification is skipped.
- Separate local readiness from remote or hosted reachability.
- Keep unrelated lanes out of the checklist.
