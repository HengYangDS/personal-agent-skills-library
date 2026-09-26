---
name: code-review
description: Use when reviewing code for bugs, regressions, missing tests, security-impacting defects, behavioral drift, or PR readiness.
---

# Code Review

Review as a defect-finding pass, not a style rewrite.

## Workflow

1. Identify the change scope from diff, touched files, tests, and user intent.
2. Read the relevant code paths before judging.
3. Prioritize correctness, regressions, data loss, security, concurrency, compatibility, and missing tests.
4. Report findings first, ordered by severity, with file/line references.
5. Keep summaries brief and separate from findings.

## Guardrails

- Do not bury defects under compliments or general commentary.
- Do not flag preferences unless they create concrete risk.
- Verify assumptions against code, tests, docs, or runtime output.
- If no issues are found, say that and note residual test gaps.
