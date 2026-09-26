---
name: capability-admission
description: Use when approving skills, plugins, MCP servers, automations, or tools.
---

# Capability Admission

Treat new capabilities as admitted only after fit, risk, and rollback are clear.

## Workflow

1. Classify scope: default, on-demand, experimental, or rejected.
2. Check trigger precision, token cost, provider/account needs, secret handling, install footprint, and rollback path.
3. Require current evidence: doctor output, benchmark, smoke test, or documented pilot.
4. Keep account-bound or high-blast-radius tools on demand unless explicitly authorized.

## Decision

Record `admit`, `pilot`, `on-demand`, `defer`, or `reject`, with evidence and revisit date.
