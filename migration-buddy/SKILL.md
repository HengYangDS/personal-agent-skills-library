---
name: migration-buddy
description: Use when planning or executing framework, dependency, schema, model, config, repo-layout, or platform migrations with compatibility and rollback concerns.
---

# Migration Buddy

Treat migrations as staged compatibility work.

## Workflow

1. Identify source version/state, target version/state, and migration authority.
2. Inventory affected files, generated surfaces, runtime config, tests, docs, and rollout paths.
3. Split work into mechanical changes, behavior changes, and cleanup.
4. Add compatibility checks or temporary shims where needed.
5. Verify old and new paths until the cutover is proven.

## Rules

- Do not combine migration and broad redesign unless requested.
- Preserve rollback or repair path until verification is complete.
- Update docs/specs only where they describe current behavior.
- Remove temporary shims after callers are migrated.
