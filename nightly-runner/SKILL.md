---
name: nightly-runner
description: Use when designing or reviewing scheduled checks, nightly jobs, recurring monitors, regression sweeps, or automation cadence.
---

# Nightly Runner

Design scheduled verification that is useful and cheap to maintain.

## Workflow

1. Define the signal the recurring job must produce.
2. Choose cadence, scope, timeout, owner, and failure notification path.
3. Keep the job deterministic and bounded; shard only when necessary.
4. Store artifacts and logs where failures can be diagnosed.
5. Add a manual reproduction command.

## Rules

- Do not create automations unless the user asks for scheduling.
- Avoid noisy jobs without an owner or action path.
- Separate nightly broad sweeps from PR-gating checks.
- Prefer existing CI or automation tools over custom schedulers.
