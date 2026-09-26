---
name: ci-fixer
description: Use when investigating failing CI across GitHub Actions, CircleCI, GitLab CI, Buildkite, or local CI reproductions before proposing fixes.
---

# CI Fixer

Debug CI from logs to a minimal verified fix.

## Workflow

1. Identify provider, branch/PR, failing job, commit, and whether failure is new or flaky.
2. Fetch logs with provider CLI or links available in the environment.
3. Classify failure: test, lint, build, dependency, cache, secret, infra, timeout, or configuration.
4. Reproduce locally when practical.
5. Apply the smallest fix and verify with focused local checks or rerun instructions.

## Rules

- Do not edit CI config before reading the failing job log.
- Separate external provider outages from repo regressions.
- Avoid committing secret values or provider-specific local state.
- For GitHub Actions PR checks, prefer the existing `gh-fix-ci` skill.
