---
name: skill-stack-doctor
description: Use when auditing installed agent Skills for source fidelity, format, task behavior, or actual consumer visibility.
---

# Skill Stack Doctor

Audit the real consumer, not a remembered profile map or static grade.

## Workflow

1. Resolve each host, agent, active Skill root, installation owner, links, and managed views. Count physical packages once; do not require Codex user Skills to equal an IDE's bundled view.
   For an active root, enumerate immediate child names and test `(child / "SKILL.md").is_file()` so directory symlinks are included. Report active names, managed links, and physical directories separately. Plain `find` does not descend symlinked Skill directories and can undercount short entrypoints.
2. Run an available Agent Skills reference validator for format and record its version and command. Inspect links, helpers, and host policy separately. Do not install a validator merely to turn an audit green.
3. Establish publisher commit and package manifest or a captured local source. Record byte-level changes, unresolved provenance, and rollback before proposing restoration.
4. Compare a representative task with and without the candidate, then verify a fresh installed consumer. Treat `plugin-eval` grades and token scores as diagnostics, not admission gates.
5. Use a supported official installer or SkillsGate Desktop for managed changes when actually available. The discontinued `npx skillsgate` TUI is not a fallback. A locked UI remains unverified.

## Legacy boundary

The local `~/.codex/tools/skill-stack-doctor/doctor.py` currently assumes a retired JetBrains `aia/codex` profile, a missing selector, and a `plugin-eval` command absent from PATH. Do not use its profile-parity result as a current health gate unless that implementation and its tests are repaired against the actual product layout. Do not recreate an old IDE profile or mirror the Codex user root to satisfy it.

Report facts, evidence, unverified limits, and next action. Format alone does not prove source fidelity, task benefit, or UI loading. Keep useful capabilities unless duplicate behavior, broken routing, or safety and privacy risk is demonstrated.
