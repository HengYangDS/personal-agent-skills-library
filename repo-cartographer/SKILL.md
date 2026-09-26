---
name: repo-cartographer
description: Use when mapping an unfamiliar repository, module, feature surface, ownership boundary, or execution path before planning code changes.
---

# Repo Cartographer

Build a repo-grounded map before making decisions that depend on structure.

## Workflow

1. Start with fast inventory commands such as `pwd`, `rg --files`, `git status --short`, and targeted `rg`.
2. Identify entrypoints, package boundaries, tests, docs, generated files, and local tooling.
3. Trace one representative path end to end instead of reading everything.
4. Record the map as:
   - core directories and responsibilities
   - command surfaces
   - source of truth and generated projections
   - relevant tests and fixtures
   - ownership or lane boundaries
5. Use the map to constrain implementation scope.

## Rules

- Do not infer authority from file names alone; verify with tooling, docs, and tests.
- Keep generated/vendor/projection surfaces distinct from source of truth.
- Prefer repo-native commands over generic build assumptions.
