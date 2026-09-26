---
name: dependency-guard
description: Use when auditing, upgrading, pinning, pruning, or assessing dependencies, lockfiles, package managers, licenses, vulnerabilities, or resolver conflicts.
---

# Dependency Guard

Change dependencies with resolver and runtime evidence.

## Workflow

1. Identify package manager, lockfile, direct pins, transitive constraints, and runtime target.
2. Check why a dependency exists before upgrading or removing it.
3. Separate security update, feature update, compatibility update, and cleanup.
4. Run focused resolver/install and tests.
5. Report direct vs transitive changes and any held-back packages.

## Rules

- Do not delete dependencies based only on name similarity.
- Preserve lockfile/source-of-truth consistency.
- Verify major upgrades against migration notes.
- Keep license/security concerns explicit.
