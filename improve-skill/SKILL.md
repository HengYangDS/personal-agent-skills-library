---
name: improve-skill
description: Use when revising an existing Skill after evaluation findings, content-loss concerns, broken triggers or references, or a measured task failure. Do not use for first-time Skill creation or package installation.
---

# Improve Skill

Improve the requested Skill's task behavior while preserving its source identity and host authority boundary. A smaller file or a better static score is not, by itself, an improvement.

## Establish the baseline

1. Resolve the exact active package, installation owner, and consumer. Inventory the entire package, including `SKILL.md`, references, scripts, assets, and UI metadata; record hashes and a rollback copy. Distinguish the publisher original, historical installed bytes, local adaptation, and any later generated candidate.
2. Identify the concrete defect and a representative task that exposes it. Record expected output, safety constraints, and a baseline result before editing. If no model/tool run is available, mark task benefit unverified rather than treating a format or score check as a substitute.
3. Read relevant source material and the platform's `skill-creator` guidance. Preserve the original package as evidence. Do not copy plugin-relative links, another user's absolute paths, automatic hooks, credentials, or host-changing commands into a personal Skill without a reviewed adaptation.

## Revise and compare

4. Make the smallest source-mapped change that corrects the defect. Keep essential procedures and supporting files reachable; improve trigger precision or progressive disclosure instead of deleting capability to reduce tokens. Record every retained, changed, added, and omitted file with a reason.
5. If `plugin-eval` and its CLI are actually installed and executable, use its analysis and improvement brief as **diagnostics** before and after the change. Do not install it implicitly. Static grade, risk band, and token estimates never admit or reject a Skill on their own.
6. Run a pressure case that failed or exposed a gap before the edit, then a representative same-task comparison with the candidate. Compare correctness, safety, useful task outcome, time, and cost; explain trade-offs rather than maximizing one metric.

## Admit or hold

7. Validate frontmatter, links, helper behavior, and host policy. Promote only from an isolated candidate with an exact preimage check, rollback path, and fresh consumer readback; preserve unrelated Skill directories and foreign profiles.
8. Report source identity, adaptation map, baseline and candidate evidence, remaining risk, and the precise claim supported. If the task comparison, authority, or consumer proof is missing, retain the candidate as a hold and do not claim a completed improvement.
