---
name: find-skills
description: Use when a user asks to find an existing agent skill or explore whether a specialized capability already exists.
---

# Find Skills

Discover candidate skills; treat installation as a separate, scoped admission decision.

## Find candidates

1. Clarify the actual task and check capabilities already available in the current agent. A new skill is not automatically better than using an existing tool or doing the task directly.
2. Search the skills.sh catalog and relevant source repositories through the host's read-only research tools. If the official `skills` CLI is already installed, its `skills find` command is another discovery option. Do not use `npx` to download a CLI implicitly.
3. For each promising result, inspect the actual `SKILL.md` and any scripts at a pinned source revision. Record the repository, path, revision, license, dependencies, maintenance signals, and requested permissions. Install counts and stars are leads, not proof of safety or task benefit.
4. Compare candidates against existing skills using a representative task. Separate package validity, content fidelity, runtime compatibility, and measurable task benefit. If a safe PoC is not possible, label the candidate unverified.

## Recommend, then admit

Present the best candidate or explain why none qualifies. Include the source link, exact revision when known, relevant trade-offs, and what remains untested. Offer to complete a scoped admission if the user wants installation.

Do not run or recommend a global, unattended install command as the default next step. Before any install, update, or sync, follow the host's software ownership policy and designated manager; identify the exact source, target directory, affected consumers, retained content, and rollback path. Use a read-only preflight and dry-run, then verify the installed bytes and each intended consumer. Discovery alone does not authorize installation or cross-consumer exposure.
