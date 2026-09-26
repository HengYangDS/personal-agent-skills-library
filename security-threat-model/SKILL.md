---
name: security-threat-model
description: Use when asked to threat-model a proposed service, architecture, or design without an existing repository, including trust boundaries, attacker capabilities, and abuse paths. Not for repository-scoped persistent models or security scan phases.
---

# Exploratory Security Threat Model

Analyze the supplied design, not imagined implementation. Treat stated design facts as evidence; label assumptions and unknown controls. A design risk is not a code vulnerability.

## Workflow

1. Set the scope, exposure, deployment and authorization assumptions, and material exclusions. Do not require a repository for a design-only request.
2. Map assets, actors, entry points, data/action flows, and concrete trust-boundary crossings.
3. Bound attacker capabilities and non-capabilities from the stated design. Do not erase stated controls or invent missing ones.
4. Prioritize a small set of realistic abuse paths. For each, connect prerequisite, attacker action, crossed boundary, impacted asset, and conditional likelihood/impact.
5. Separate known controls from unspecified or unverified controls. Tie each important path to a specific mitigation and a falsifiable test or detection check.
6. Ask only questions whose answers would materially change scope or priority; otherwise proceed with explicit conditional assumptions.

Return a concise in-chat analysis unless the user requests an artifact. Do not scan a nonexistent repository, claim a discovered code flaw, probe a service, or write a file without a request. For a repository-scoped or persistent threat model, use the available `codex-security:threat-model` workflow instead of substituting this design-only Skill.
