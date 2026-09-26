---
name: pr-narrator
description: Use when writing or reviewing PR descriptions, change summaries, reviewer notes, testing evidence, risk sections, or merge readiness notes.
---

# PR Narrator

Explain a change so reviewers can verify it quickly.

## Workflow

1. Inspect current diff, commits, tests, and linked issue context.
2. Summarize what changed and why.
3. List verification commands and outcomes.
4. Call out risks, migrations, screenshots, or follow-up work.
5. Keep the PR body aligned with actual current diff.

## Rules

- Do not include claims unsupported by the diff or tests.
- Separate user-visible changes from internal cleanup.
- Keep reviewer instructions concrete.
- Mention skipped tests and residual risk.
