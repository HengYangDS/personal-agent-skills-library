---
name: context-pack
description: Use when preparing a compact handoff, resumption bundle, or subagent brief from repo files, plans, terminal output, decisions, and current blockers.
---

# Context Pack

Package only the context needed for another agent, thread, or future session to continue without re-discovery.

## Workflow

1. Identify the audience: same thread resume, new Codex thread, subagent, reviewer, or human handoff.
2. Gather current truth from plans, changed files, tests, terminal output, and explicit user constraints.
3. Separate confirmed facts from assumptions and stale memory.
4. Write a compact pack with:
   - objective
   - current state
   - files touched or relevant
   - commands run and results
   - blockers or risks
   - next concrete actions
5. Keep the pack copyable; omit long logs unless the exact error text is needed.

## Rules

- Prefer current repo or workstation evidence over old narrative.
- Include absolute paths for local files when the pack targets another Codex session.
- Mark foreign or out-of-scope lanes explicitly.
- Do not turn the pack into a broad architecture report; keep it continuation-oriented.
