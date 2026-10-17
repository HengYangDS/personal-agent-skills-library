---
name: automation-governance
description: Use when creating, auditing, updating, or retiring reminders, monitors, recurring jobs, or Codex automations.
---

# Automation Governance

Use the current platform owner to review or manage an explicitly requested automation. The full same-name Apache-2.0 source from `monoes/monomind` stable `v2.22.0` at `9332d4db922f1db0e13afa7c93f08834b23e9464` is retained unchanged in [references/automation-governance.md](references/automation-governance.md), with its complete notice. This is a qualified same-task forward adaptation, not proof that the former short card descended from this publisher.

## Review intent before effects

Read the full original governance procedure when deciding which work should be automated. Identify the requested outcome, current manual/native path, maturity, frequency, data sensitivity, external writes, benefit, failure cost and maintenance. Prefer no automation or partial automation when it is simpler or an effect cannot be safely owned. Do not fabricate saved time, frequency, scale or a numerical score.

For this user, monitors and health checks default to: read-only (no auto-fix), deterministic (no LLM in the loop), local-only delivery, and silent unless a finding is new relative to an accepted baseline whose entries each carry a reason. An auto-fixing, LLM-driven or push-notifying check needs an explicit request.

Record one explicit recommendation: `admit`, `pilot`, `on-demand`, `defer`, or `reject`, with the actual task/risk evidence. Publisher labels and a four-dimensional rubric are useful review prompts, not additional approval authority. Unknown owners/inputs/cadence remain unknown; a technically possible workflow is not requested automation.

## Resolve the native owner and exact state

1. Identify the actual consumer, automation type, owner, ID, native store, schedule/timezone, inputs, allowed actions, output/notification behavior and stop condition. Keep reminders, recurring Agent tasks and CI checks distinct.
2. Inspect matching existing automations through the current platform tools; use name/prompt/ID and read the complete current object. Update the original match rather than create a duplicate. Do not dump unrelated private task content or credentials.
3. Preview the exact add/change/withdrawal, source, target, affected fields, preserved settings and rollback. A human-readable proposal or supported dry-run is a preview, not completed mutation.
4. Use original native tools/configuration only. For Codex App scheduling, discover the current `automation_update` contract before writing. Heartbeats are the default for thread follow-ups; standalone jobs need the user's actual project/type intent. Use the original view/create/update/delete API and exact resolved ID, not shell cron, raw directives or an invented scheduler.
5. Preserve omitted settings and explicit user choices. Keep notification preference in the native field, not the prompt. Do not display raw RRULE syntax to the user or insert a cadence they did not request. Follow a cancellation request; a Skill repair does not authorize recreating a retired job.

## Bound execution and recovery

Define the signal, prerequisite/input validation, authorization boundary, native concurrency/duplicate protection, exact write, result check, output evidence and manual recovery. Idempotency must match the actual action; do not call an irreversible transfer/post safe merely because a request has an ID. Record how overlapping or repeated events are refused or coalesced.

Set caller-owned deadlines, finite retry conditions and exact owned-process cleanup. Unchanged 401/403 stops the dependent action without login, scope widening or repeated password prompts. Secret values stay with their existing native store; logs contain necessary nonsecret metadata only.

Review successful input, invalid input, dependency refusal, duplicate delivery, withdrawal/stop and restore/manual fallback before claiming reliable execution. Run only the authorized relevant controls; an illustrative fixed test count or 100x-load example is not mandatory model spend or permission to load a live service.

## Apply and accept only the requested change

For an authorized mutation, use the exact original ID/native transaction. Re-read the native store by the returned ID before reporting success — a create response alone is not proof the record persisted. Trigger one manual run in the real scheduler environment, which can differ from an interactive shell. Verify the returned state, effective schedule/timezone, enabled/paused state, complete relevant fields, preserved settings and exact destination. A created record is not proof that the job ran or that cancellation revoked all active consumers; qualify those separately through the native owner.

Retain a reversible state/config preimage when safe; do not copy credentials or a whole private database. After withdrawal, verify native absence/refusal and any exact running-job lifecycle. Preserve user sessions and foreign jobs. Close the batch with facts, evidence, unproved execution/UI limits, next action and exact disposable cleanup.

## Source qualifications

The publisher's naming/scoring/flow conventions are examples, not a new global framework. Use the existing task and platform owner; do not install the Monomind product, standardize all repositories or add automatic memory/schedules because the reference mentions governance. Read-only review stays read-only until the exact effect is requested.
