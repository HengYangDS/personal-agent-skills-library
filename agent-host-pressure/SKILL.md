---
name: agent-host-pressure
description: Use when agents feel slow.
---
# Agent Host Pressure

Measure Codex, MCP, IDE, and jobs before diagnosing a user-visible slowdown.

## Productivity-first resource rule

High CPU, load, RSS, MCP process count, or agent fan-out is productive
utilization on this workstation, not a defect or a cleanup trigger by itself.
Classify a finding only from a concrete mechanism failure, duplicated
unproductive work, memory pressure, task failure, or reproducible user-visible
degradation. Preserve capabilities and repair the mechanism; never reduce
features or lifecycle merely to lower utilization.
