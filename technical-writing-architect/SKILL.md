---
name: technical-writing-architect
description: Use when writing technical docs or runbooks.
---

# Technical Writing Architect

## Workflow

Use for technical docs, architecture notes, runbooks, setup guides, API docs, README files, and migrations.

1. Define audience, task, prerequisites, authority, owner, and update trigger.
2. Map risky claims to evidence: commands, paths, configs, tests, logs, or sources.
3. Use the smallest useful structure: purpose, prerequisites, procedure, verification, troubleshooting, maintenance.
4. Write in task order; keep concepts near the step where they matter.
5. Verify commands, paths, options, examples, and links.
6. Remove duplicate truth or point to the canonical home.

## Template

Use `assets/technical-doc.md` when a reusable starting structure is helpful.

## Completion Gate

- Reader can tell whether the doc applies to their case.
- Every risky claim has a verification path or source.
- Commands and examples are current enough for the stated environment.
- Ownership, freshness, and known gaps are visible.
