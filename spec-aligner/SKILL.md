---
name: spec-aligner
description: Use when reconciling implementation, tests, docs, specs, OpenSpec, Backlog, PRD text, or user requirements to find drift and define authoritative behavior.
---

# Spec Aligner

Resolve drift between what the system says, what it does, and what the user wants.

## Workflow

1. List competing authorities: current user instruction, code, tests, specs, docs, tickets, generated files, and dated evidence.
2. Rank authority using project-local policy; absent a stronger local rule, rank current user, code, tests, specs, docs, generated files, then dated evidence.
3. Compare implementation and tests against the selected authority.
4. Classify each difference as a bug, stale docs, missing spec, deliberate divergence, or open question.
5. Change only canonical truth; preserve historical records and projection files.

## Rules

- Use absolute dates for stale or relative claims.
- Do not flatten history into current truth.
- Stop for a narrow decision when authority is ambiguous.
