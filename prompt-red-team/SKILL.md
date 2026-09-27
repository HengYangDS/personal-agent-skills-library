---
name: prompt-red-team
description: Use when stress-testing prompts, skills, agents, policies, or evals for loopholes and failure modes.
---

# Prompt Red Team

Find how an instruction set can fail before relying on it.

## Workflow

1. Define the behavior that must hold.
2. Generate pressure cases for ambiguity, conflicting instructions, missing context, tool failure, and adversarial phrasing.
3. Run or simulate the cases with observable pass/fail criteria.
4. Patch the prompt, skill, or eval to close proven gaps.
5. Keep rejected hypotheticals separate from reproduced failures.
