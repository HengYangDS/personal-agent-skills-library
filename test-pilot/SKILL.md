---
name: test-pilot
description: Use when deciding, designing, or running focused tests for a feature, bugfix, refactor, migration, or verification claim.
---

# Test Pilot

Host integration (1 October 2026): keeps the complete current focused test/execution procedure and adds the full `phuryn/pm-skills` stable `v2.1.0` test-scenarios procedure at `18468a95b427e70e258b51389796367c6f684e7d`, with its MIT notice. Existing UI metadata stays in-package. This does not establish the old card's first intellectual ancestry.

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

## Complete scenario design and execution

Read [`references/test-scenarios.md`](references/test-scenarios.md) when a requested feature, migration or acceptance claim needs an independently repeatable test plan. Its full eight-step process, actor/preconditions/action/expected template and example are retained; example product counts and timings are illustrative, not new project requirements.

1. Resolve the exact intended acceptance, current source/installed consumer and requested test scope before choosing a runner. Code/tests showing the same behavior cannot authorize rewriting a promised contract. Prefer the existing repository/official/native test command, fixtures and lockfiles rather than another test framework or homemade controller.
2. Bind each case to its actor, prerequisites, inputs, source/package digest, actual action, observable expected result, cleanup and evidence. Exercise the target regression/negative boundary; preserve unrelated user/foreign state. A dry-run, sample, static parser or package link proves only its exact scope.
3. Inspect actual effects of the selected test, including helper/server startup, external requests, credentials, generated state and signed source changes. Use caller-owned output/fixtures and deadlines where needed; stop on unchanged authentication denial or a frozen budget. Do not change a model/provider/effort, weaken native policies, create a timer or take foreground just to make a test green.
4. Retain the exact command/output and input/source identity for each executed case. Separate passing native discovery, complete source read, model task outcome, natural triggering and running-UI acceptance. Proposed/aborted/blocked cases stay explicitly unexecuted, and cleanup is part of the actual verification.
