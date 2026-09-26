---
name: refactor-lens
description: Use when planning or reviewing refactors, simplifications, module splits, API boundary cleanup, or behavior-preserving code restructuring.
---

# Refactor Lens

Refactor only when the target shape and behavior guardrails are clear.

## Workflow

1. Define the refactor goal and non-goals.
2. Identify public contracts, tests, fixtures, generated surfaces, and downstream callers.
3. Choose the smallest behavior-preserving step.
4. Add or run tests that protect the current contract.
5. Make the change, then verify behavior and note residual risk.

## Rules

- Do not mix unrelated cleanup with the target refactor.
- Keep compatibility shims only when callers require them.
- Prefer deleting speculative abstractions over moving them.
- Separate refactor findings from correctness/security findings.
