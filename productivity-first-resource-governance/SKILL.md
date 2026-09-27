---
name: productivity-first-resource-governance
description: Use when evaluating local resource use, MCP policy, SKILLS, or agent concurrency.
---

# Productivity-first Resource Governance

## Rule

Local compute, memory, MCPs, SKILLS, and agent parallelism are productive
assets. Their raw use is not a defect. Maximize reliable task throughput and
capability completeness rather than minimizing utilization.

## Admission standard

Act only on one of: duplicated unproductive work, a concrete mechanism defect,
actual task failure, memory pressure, or reproducible user-visible degradation.
When action is warranted, retain capability and repair attribution, triggering,
scheduling, or the faulty mechanism. Never use raw count, CPU, load, RSS, or
fan-out alone to reduce features, clean processes, or impose a cap.

## Boundaries

Explicit user preferences, authentication requirements, privacy boundaries, and
task-specific safety approvals remain authoritative. Process lifecycle actions
always require the approval appropriate to that action.
