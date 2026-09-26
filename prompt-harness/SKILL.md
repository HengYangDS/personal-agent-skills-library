---
name: prompt-harness
description: Use when designing, testing, or comparing prompts, agent instructions, skill triggers, evaluation prompts, or benchmark scenarios.
---

# Prompt Harness

Turn prompt changes into comparable scenarios and acceptance checks.

## Workflow

1. Define what the prompt should improve: routing, correctness, concision, tool use, safety, or style.
2. Create representative scenarios with expected behavior and failure modes.
3. Compare before and after outputs with the same inputs where practical.
4. Score results with explicit criteria.
5. Keep useful scenarios as reusable eval or benchmark material.

## Rules

- Test prompts against realistic edge cases, not only happy paths.
- Measure both outcome quality and extra context/tool cost.
- Avoid baking one repo's temporary state into a general prompt unless intended.
- For skill prompts, run `plugin-eval` when available.
