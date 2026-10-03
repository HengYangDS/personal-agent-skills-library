---
name: refactor-lens
description: Use when planning or reviewing refactors, simplifications, module splits, API boundary cleanup, or behavior-preserving code restructuring.
---

# Refactor Lens

This source-mapped host package replaces the former thin workflow with complete `refactor-plan` from `github/awesome-copilot` at `143a3d976b3c1603cc8932984d5e1f28501cb5fc` and `code-simplification` from Addy Osmani's stable `0.6.11`, commit `2686b620fc1fed2e8f60c704839c766b8594c6b6`. Both full original procedures and MIT notices are retained, unchanged, inside this package. This is a role-matched forward replacement/adaptation, not proof of the old card's publisher ancestry.

## Select the full procedure

- For a refactor plan, impact assessment, module split or API-boundary change, read [the full refactor-plan](references/refactor-plan.md). Start in read-only mode and use the existing requested task/spec owner, not a second plan file or tracker.
- For an authorized behavior-preserving implementation or readability review, read [the full code-simplification procedure](references/code-simplification.md). Its complete examples, reasoning, incremental checks and verification stay available; the scope and semantic qualifications below govern their use.
- For both, determine current behavior and intended outcome before suggesting a new structure. Do not substitute smaller code for the user's actual functionality or treat a class/function line threshold as proof of poor design.

## Current contract and authority

1. Resolve the actual repository/work lane, owners, selected files and requested mode. Identify callers, public contracts, side effects, errors, async boundaries, data semantics and current tests before writing.
2. Keep the approved target, non-goals and acceptance at their existing owner. A template's staged types/implementation/tests sequence is a suggestion; use the real dependency order and independently verifiable thin slices. Do not invent a new plan, spec, tracker or framework to satisfy the reference format.
3. Plan-only stays read-only. An unapproved implementation asks for the missing decision; an already explicit instruction to proceed without another review is honored. Loading this Skill never authorizes unrelated refactoring, commits, publication, dependency changes, delegation or credential access.
4. An intended API, behavior, performance or data-semantic change is a migration/feature change, not a behavior-preserving refactor. State it explicitly and use its actual compatibility/acceptance contract; do not quietly alter tests until they pass.
5. For a true refactor, preserve return values/types, exception type/message/ordering, mutation, alias/identity, callback count, resource lifetime and synchronous/asynchronous behavior that callers observe. Tests cover those concrete observables, not just happy-path equality or fewer lines.

## Qualify publisher examples before copying

The complete raw examples are preserved as publisher source, not blanket proofs:

- Removing an `async` wrapper can change synchronous exceptions into or out of rejected promises, return identity and scheduling. Verify the exact caller contract before that transformation.
- The publisher's ordinary `if (user.nickname)` and `user.nickname || user.fullName` example agrees for a plain record with stable property values, including falsy values. Repeated getter/proxy reads can still change count, errors or side effects. Separately, replacing an undefined-only check with `||` changes legitimate falsy values; do not conflate these two contracts.
- Factoring loops, comprehensions, predicates or React conditions can alter order, short-circuiting, exceptions, mutation and reference identity. Characterize the actual contract, then verify the candidate.
- The source's line-count heuristics, "Rule of 500", separate-PR preference and test/build recommendations are advisory. Follow the current repository's tools, lockfiles, author policy and actual user scope; do not automatically add codemods, runtimes, commits or PRs.

## Verify and close the change

Use the complete selected procedure and current native tasks. Freeze the preimage, add or run only the relevant characterization/contract controls, implement one reviewable step, then verify the exact changed tree and known callers. A green test suite is evidence only for its covered behavior; do not claim equivalence for untested contracts.

Compare before/after against the requested readability or boundary goal without fabricated metrics. Preserve unrelated work, stricter permissions and failed evidence. Roll back only the task-owned delta when a control fails; no stash/reset or reversal of another writer's changes. Report facts, evidence, unresolved risk and next action. Source fidelity and native reading do not prove independent task advantage or reliable spontaneous selection.
