---
name: test-pilot
description: Use when deciding, designing, or running focused tests for a feature, bugfix, refactor, migration, or verification claim.
---

# Test Pilot

Turn a change or claim into the smallest credible verification path.

## Workflow

1. State the behavior or risk being verified.
2. Locate existing test patterns before adding new ones.
3. Choose test level: unit, integration, snapshot, browser, CLI smoke, or repo-native check.
4. Add or run focused tests that would fail for the target regression.
5. Report exact commands and outcomes.

## Rules

- Match test breadth to blast radius.
- Prefer existing fixtures and repo-native test commands.
- Do not claim fixed or complete without fresh verification output.
- If tests are impossible or too expensive, state the residual risk and best available smoke check.
