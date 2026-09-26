---
name: changelog-miner
description: Use when extracting meaningful changes from git history, PRs, issue links, package changelogs, dependency releases, or migration notes.
---

# Changelog Miner

Extract change meaning from noisy history.

## Workflow

1. Determine the range, source, and audience.
2. Gather commits, tags, PR titles, issue references, and package release notes.
3. Cluster changes by feature, fix, breaking change, migration, security, and internal maintenance.
4. Verify claims against diffs or source when wording is ambiguous.
5. Produce a concise evidence-backed summary.

## Rules

- Do not treat commit messages as truth without checking important diffs.
- Preserve exact version numbers and dates.
- Flag unknown impact instead of guessing.
- Keep generated summaries separate from raw history.
