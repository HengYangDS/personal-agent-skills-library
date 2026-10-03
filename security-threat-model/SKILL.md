---
name: security-threat-model
description: Use when asked to threat-model a proposed service, architecture, or design without an existing repository, including trust boundaries, attacker capabilities, and abuse paths. Not for repository-scoped persistent models or security scan phases.
---

# Exploratory Security Threat Model

Threat-model the supplied proposed design, not imagined code. This package retains full MIT `wshobson/agents` STRIDE analysis and threat-mitigation-mapping procedures/resources at `156b7a5e7a8b93642628a339ee4039c925b34c7f`. They are same-task forward references, not proof of the former card's publisher ancestry. The full same-name OpenAI counterpart is repository-grounded; for that task use the available original native repository workflow rather than this design-only route.

## Scope and evidence

Resolve the intended system, purpose, actors, data/actions, exposure, tenant boundary, dependencies and permitted analysis. Existing design facts and stated controls are evidence; assumptions and unknown implementation remain conditional. Do not require a nonexistent repository, probe a service or claim a discovered code vulnerability from a proposed architecture.

Read [the complete STRIDE procedure](references/stride-analysis-patterns/stride-analysis-patterns.md) and [full examples/questionnaires/DFD/interaction methods](references/stride-analysis-patterns/references/details.md) when enumerating design threats. Prefer a small set of concrete abuse paths over copying its sample threat list or generating a finding for each acronym.

## Build the threat model

1. Identify assets that materially drive risk: private data, credentials, integrity-critical configuration/results, availability and audit evidence. Distinguish runtime, build/admin, examples and external systems.
2. Map actors, entry points, data/action flows and specific trust-boundary crossings. Keep source/target/protocol, authentication, authorization, integrity/encryption and resource controls separate. Text is enough unless the user requests a diagram.
3. Bound attacker capabilities and non-capabilities from the actual exposure/identity. Do not erase stated controls or treat a normal authenticated user as an administrator without evidence.
4. Use STRIDE prompts for applicable actor/process/store/interaction edges. A generic matrix row is a candidate question, not a confirmed threat. If a relevant edge/type is absent from the example map, analyze it explicitly rather than assume no threat.
5. For each material path connect prerequisite, attacker action, crossed boundary, impacted asset, stated/unknown control and realistic consequence. Deduplicate paths that share the same cause; label unresolved assumptions.
6. Prioritize conditional likelihood and impact with the existing rubric or clear qualitative reasoning. The publisher's numeric multiplication, severity table, deadlines and “top ten” are illustrative—not measured probability, risk acceptance or a coverage cutoff.

## Map controls to falsifiable evidence

Read [the complete mitigation procedure](references/threat-mitigation-mapping/threat-mitigation-mapping.md) and [full control/testing templates](references/threat-mitigation-mapping/references/details.md) for a requested remediation or control-coverage plan. Separate proposed, implemented and verified controls. Tie each path to a concrete boundary enforcement, failure test or useful detection signal, and state residual risk.

Examples: confirm unauthorized cross-tenant requests are refused on the exact action, malformed/replayed input cannot cross the boundary, withdrawn identities cannot continue calling through a loaded connection, and secret values do not reach logs or child processes. These are proposed tests unless authorized and actually executed; no penetration test, credential read, production write or authentication change follows from this Skill.

The retained Python templates are reference scaffolds, not an installed scanner or calibrated risk engine. Their average coverage/effectiveness and “defense in depth” count can hide a missing crucial control; a generic library cannot prove secure deployment. Unknown/unmapped threats are not safe, and adding a weak control can lower an arithmetic average without changing actual protection. Optional dependency/budget algorithms need their actual inputs and runtime checks before use; do not copy incomplete examples into a new controller.

## Review and deliver

Check each in-scope entry and boundary against the actual threat/control paths, not a generic matrix count. Preserve supplied assets, constraints and explicit non-goals; separate known controls from gaps and recommendations. Ask only questions that materially change scope/ranking; otherwise proceed with explicit conditions. Do not demand an extra approval or fixed report file for an in-chat design review.

Return facts, conditional abuse paths, priorities, mitigations/test ideas, assumptions and unproved limits. A source/diagram/template run is not a vulnerability finding, full AppSec coverage or compliance acceptance. Keep current native policy and models, private inputs and unrelated work unchanged.
