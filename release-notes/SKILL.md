---
name: release-notes
description: Use when drafting release notes, changelog entries, upgrade notes, migration notes, or user-facing summaries from commits, PRs, issues, or diffs.
---

# Release Notes

Turn changes into accurate user-facing release text.

## Workflow

1. Identify release range and audience.
2. Gather commits, PRs, issues, migration notes, breaking changes, and known fixes.
3. Group by user-visible impact: added, changed, fixed, removed, security, migration.
4. Exclude internal churn unless it matters to users or operators.
5. Flag uncertain items for verification instead of inventing impact.

## Rules

- Use current git/PR evidence when available.
- Do not overstate unreleased or unmerged work.
- Separate breaking changes and required actions.
- Keep wording concise and scannable.
