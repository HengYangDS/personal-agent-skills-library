---
name: incident-runbook
description: Use when handling live incidents, outages, regressions, degraded service or urgent production triage, or producing the associated operational procedure and evidence-backed postmortem. Not permission to change production.
---

# Incident Runbook

Host adaptation (1 October 2026): keeps the existing stabilization/diagnosis role and adds the complete `writing-runbooks` and `writing-postmortems` procedures from `riekelt/technical-writer` stable `v1.8.4`, commit `85e53729dd959a2795d593d6769068e342cf3486`, with its MIT notice. Both full modes are reachable inside this package; this does not establish the older local card's intellectual ancestry.

Stabilize first, then diagnose and document. Do not turn an incident write-up into permission for a host/service change, password prompt, new scheduler or vendor patch.

## Workflow

1. Confirm impact, scope, start time, owners, and current mitigation. Use current observable evidence; leave duration, severity and historical initiator unknown when the sources do not establish them.
2. Preserve evidence while avoiding risky broad changes. Resolve the exact affected owner, root, identity, input and effect. Separate active/foreign state from proved disposable residue; a successful diagnostic label does not prove it was read-only.
3. Separate mitigation, root-cause analysis, and permanent fix. Bind each proposed live effect to its actual authority, existing native tool, exact dry-run and reversible preimage. Do not retry a write until its first effect is known; unchanged authentication failure stops the dependent operation without login or password loops.
4. Communicate status with source timestamps, present impact, verified action/result, unresolved gaps and the next bounded decision. A record timestamp is not an invented outage start; fixture health is not live-provider health.
5. After each admitted repair, verify the exact affected surface and preserved siblings. Compare file/hash/mode and consumer behavior where relevant; metadata alone, a green test or a process existing does not prove full recovery. Perform only exact authorized cleanup.
6. For an executable response/recovery guide, read [`writing-runbooks.md`](writing-runbooks.md). Keep risk, actor, tested branches, ordering, rollback and an observable end check next to the steps. Do not rerun risky production work just to make the document look tested.
7. At stable recovery, read [`writing-postmortems.md`](writing-postmortems.md). Preserve facts, mechanism, wrong turns and owned acceptance. Use `issue-gardener` for a requested follow-up draft and `decision-log` only for an authorized decision record; the existing task/issue owner retains progress.

## Mode boundaries

- A live incident uses bounded triage and the relevant existing service runbook. The publisher writing mode structures that document; it is not an incident command plane.
- A guide with no executed branch is Draft. Label untested variants individually and preserve actual command results independently from proposed instructions.
- A postmortem is a historical artifact, not a self-reviewed release approval or a new tracker. Link existing accepted work; draft missing follow-ups at the owning system, without automatic filing or duplicate ledgers.
- For substantial technical prose, use the existing `technical-writing-architect` foundation. The requested schema, organizational taxonomy and author policy outrank advisory publisher style. Keep credentials, native model choices and the user's foreground unchanged.
