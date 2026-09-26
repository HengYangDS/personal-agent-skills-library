---
name: acceptance-evidence-gate
description: Use when completion, readiness, or verification claims need evidence.
---

# Acceptance Evidence Gate

Use this before accepting completion claims.

## Workflow

1. Identify the claim: task id, expected behavior, owner, and current status.
2. Require an acceptance statement, evidence path, verification command, and known limits.
3. Re-run or inspect the cited evidence when cheap; otherwise mark the claim as unverified.
4. If evidence is missing, downgrade `done` to `in_progress` or record a blocker instead of accepting completion.

## Minimum Evidence

| Field | Required content |
|---|---|
| acceptance | What condition makes the work done |
| evidence | File, output, report, test, transcript, or command |
| verifier | Command or inspection used to prove it |
| limits | Known caveats and what is not proven |

Do not use this to create heavyweight process. Keep the gate local and proportional.
