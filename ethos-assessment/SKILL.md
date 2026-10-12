---
name: ethos-assessment
description: "Perform a comprehensive ETHOS repository review using the ETHOS CLI workflow (orient, status, plan, prove, land, publish)."
version: 1.0.0
author: yheng
license: MIT
tags: [ethos, repository, governance, review]
---

# ETHOS Assessment Skill

## When to use
- You need a systematic, evidence‑grounded review of an ETHOS‑managed repository.
- The repository is expected to follow the ETHOS governance loop (status → plan → prove → land → publish).
- You want a reproducible checklist that can be run repeatedly on CI or locally.

## Trigger
`ethos-assessment <repo-path>` – the skill assumes the current working directory is the target repo or you pass an absolute path.

## Step‑by‑step procedure
1. **Orient** – get a read‑only snapshot of the repository role, capabilities, and external Work Lanes.
   ```bash
   ethos orient --json
   ```
   Capture the JSON output for later reference.
2. **Status** – verify the repository is clean and ready.
   ```bash
   ethos status --json
   ```
3. **Plan** – generate the action graph (status → plan → prove).
   ```bash
   ethos plan --json
   ```
   The plan should report `changed: false` if no pending modifications.
4. **Prove** – run the guard‑rail proof step to collect evidence.
   ```bash
   ethos prove --json
   ```
   If this succeeds, the workflow can proceed to landing.
5. **Land** (optional) – move the candidate change into the candidate branch.
   ```bash
   ethos land --json
   ```
6. **Publish** (optional) – prepare the repository for release.
   ```bash
   ethos publish --json
   ```

## Pitfalls & advisory notes
- **Unbound Work Lanes**: `ethos status` may report `unbound_work_lane_count`. Bind them via `ethos lane bind …` before proceeding.
- **Missing Leases**: `missing_lease_count` indicates needed leases; create with `ethos lease create`.
- **Dirty Foreign Lanes**: Resolve or sync using `ethos lane status` and `ethos lane sync`.
- **Coordination Advisories**: Review the `coordination_advisory_count` items; they often point to required stakeholder actions.
- **Proof Failures**: If `ethos prove` returns errors, inspect the `gate_results` field and address the failing gate before landing.

## References
- `references/example-output.md` – trimmed example JSON outputs from a real run (status, plan, proof).
- ETHOS documentation: https://github.com/NousResearch/ethos (keep up‑to‑date).

---

*This skill is intended for agents that need a repeatable, auditable ETHOS review workflow. It encodes the preferred sequence and common failure points, reducing the need for ad‑hoc reasoning in each session.*