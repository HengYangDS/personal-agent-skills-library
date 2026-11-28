---
name: nightly-runner
description: Use when designing or reviewing scheduled checks, nightly jobs, recurring monitors, regression sweeps, or automation cadence.
---

# Nightly Runner

Design or review useful scheduled verification without creating a schedule unless requested. The complete MIT Addy Osmani `ci-cd-and-automation` stable 0.6.18 procedure (the bytes of the GitHub-verified signed commit `5695183d6b0aa4b1573498273fe45288b22442e1`, identical to the unsigned 0.6.18 release commit) is retained unchanged in [references/ci-cd-and-automation.md](references/ci-cd-and-automation.md), with full notice. It supplies the concrete native CI/gate/rollout/diagnosis examples missing from the former cadence card. This is a same-task forward reference adaptation, not historical ancestry.

## Decide whether recurrence is useful

Identify the signal, owning project/service, current manual/CI path, failure consequence, evidence consumer and meaningful action. If a bounded upfront check and immediate acceptance suffice, prefer that over a monitor. No new nightly job, auto-optimization, lesson memory or wakeup follows from a Skill repair or a mention of cadence.

Separate fast PR gates from broader scheduled sweeps and user reminders. Keep required PR verification required; do not move it out of the merge gate merely to make CI faster. Remove/reduce noise only after checking the relevant task/owner and preserving true failures.

## Define one bounded native job

Read the complete publisher CI procedure for a requested job design or review. Resolve original CI/automation owner, actual runtime/dependency lock, input revision/range, minimum useful cases, artifact location, manual reproduction, concurrency policy and deadline. Choose cadence from observed freshness/latency needs, with the actual timezone; do not invent a frequency, volume or resource budget.

Define native duplicate/coalescing rules, validation, subprocess deadline/owned cleanup, finite recovery and fail-fast authentication. An unchanged 401/403 or missing permission is not a reason to log in, ask repeatedly for a password, loosen security or schedule retries. Preserve credentials at their current owner.

Select tests for the actual signal: a useful positive, wrong input, known failure/nonzero result, interrupted/late run, duplicate invocation, result retention and recovery. A percentage alone can be vacuous; require evidence that the intended scenario executed. Fixtures/parser/configuration are not live provider, configured model or publication proof.

## Use existing executors

Prefer original declarative CI tasks or the current platform automation API, not a custom scheduler, shell controller or PowerShell replacement. Read its actual supported schema and exact target/preset effects before a write. Keep user-selected Python compatibility and repository locks; do not copy sample action versions, mutable `npx` installers, containers, remote deploy/token flags or service restarts into a new host path automatically.

The full source's “no gate skipped”, under-ten-minute CI, one-review rule, rollout percentages and fifteen-minute observation window are examples, not this project's acceptance. Preserve the actual owner's required gates and allowed observation/deploy scope. A flags cleanup date or Dependabot schedule is not permission to create a timer. Native job parallelism does not authorize extra agents.

## Evidence and quiet failure routing

Use current revision/inputs, complete result/exit/timeout and exact artifact identity. Mark skipped, held, partial, stale and failed checks explicitly. Notify only on the requested meaningful outcome or actionable change; unchanged non-actionable state stays quiet when the user's policy says so. Keep notification preference in the platform's native fields.

Do not overwrite prior failed evidence or interpret missing output as pass. Link the run result to its actual input/source/consumer, not just a script path. A completed native record does not prove every Agent or GUI consumed it.

## Apply only when scheduling is requested

Preview the exact source/parent/target/native object/fields, preserved state and rollback. Find an existing matching job before creating one. For an authorized effect, use original tools and exact IDs; verify schedule, enabled state, manual reproduction, output reading and failure/stop/restore behavior at the required consumer. No user foreground takeover or session restart.

For review-only, deliver the useful/non-useful decision, precise gaps, a bounded proposed job/manual path and remaining unknowns without edits. After an authorized batch, verify current state and exact disposable cleanup; preserve foreign jobs/runs and durable artifacts. No automatic future execution or general reliability claim follows from native source reading alone.
