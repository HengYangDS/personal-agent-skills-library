---
name: "onboarding-map"
description: "Use when creating onboarding guides, whole-repo orientation, role-specific first-task paths, local setup or newcomer troubleshooting. Includes the complete upstream codebase-onboarding procedure and templates; not a one-symbol lookup or automatic setup run."
---

# Onboarding Map — Complete Source

Host integration: complete `alirezarezvani/claude-skills` stable `v2.14.18` `codebase-onboarding` at `d3cc4c620288c571a95efc898edc91f522acaa7f`, with the full original analyzer, both templates and MIT notice. Existing UI, source ID and consumer choices stay with Skills Manager. This is a same-task forward source, not the old card's historical parent.

## Ground the actual newcomer task

- Read current user/project and inherited instructions, approved purpose, ownership and canonical docs before interpreting structure. Distinguish source, generated/retained evidence, runtime and foreign work lanes.
- Choose the target role and useful first task. Establish actual manifest/workspace/bin/entrypoint/config/export paths and verification/troubleshooting checkpoints rather than describe every folder or infer importance from size.
- The unchanged upstream analyzer is optional coarse file/statistics support. It can include foreign worktrees and omit `.mjs`; its language counts do not identify the real stack or architecture. Cross-check actual manifests, declared workspaces and public entrypoints before using its results. No helper/vendor patch or extra scanner is required.
- Resolve the loaded Skill directory and invoke its script by an absolute path with the existing qualified Python runtime. No install/build/migration/deploy, service startup, credential access or foreground work is authorized by onboarding examples. Report structurally checked commands separately from actually run commands.
- Preserve the task's intended commitments and full templates. Node/pnpm/Docker/database/tool versions, timings and sample URLs below are examples, not this host's prerequisites. Notion/Confluence samples are external writes only when explicitly requested. Link existing canonical documents; do not create a competing truth or progress owner.


**Tier:** POWERFUL  
**Category:** Engineering  
**Domain:** Documentation / Developer Experience

---

## Overview

Analyze a codebase and generate onboarding documentation for engineers, tech leads, and contractors. This skill is optimized for fast fact-gathering and repeatable onboarding outputs.

## Core Capabilities

- Architecture and stack discovery from repository signals
- Key file and config inventory for new contributors
- Local setup and common-task guidance generation
- Audience-aware documentation framing
- Debugging and contribution checklist scaffolding

---

## When to Use

- Onboarding a new team member or contractor
- Rebuilding stale project docs after large refactors
- Preparing internal handoff documentation
- Creating a standardized onboarding packet for services

---

## Quick Start

```bash
# 1) Gather codebase facts
<qualified-python> <loaded-skill-directory>/scripts/codebase_analyzer.py /path/to/repo

# 2) Export machine-readable output
<qualified-python> <loaded-skill-directory>/scripts/codebase_analyzer.py /path/to/repo --json

# 3) Use the template to draft onboarding docs
# See references/onboarding-template.md
```

---

## Recommended Workflow

1. Run `scripts/codebase_analyzer.py` against the target repository.
2. Capture key signals: file counts, detected languages, config files, top-level structure.
3. Fill the onboarding template in `references/onboarding-template.md`.
4. Tailor output depth by audience:
   - Junior: setup + guardrails
   - Senior: architecture + operational concerns
   - Contractor: scoped ownership + integration boundaries

---

## Onboarding Document Template

Detailed template and section examples live in:
- `references/onboarding-template.md`
- `references/output-format-templates.md`

---

## Common Pitfalls

- Writing docs without validating setup commands on a clean environment
- Mixing architecture deep-dives into contractor-oriented docs
- Omitting troubleshooting and verification steps
- Letting onboarding docs drift from current repo state

## Best Practices

1. Keep setup instructions executable and time-bounded.
2. Document the "why" for key architectural decisions.
3. Update docs in the same PR as behavior changes.
4. Treat onboarding docs as living operational assets, not one-time deliverables.
