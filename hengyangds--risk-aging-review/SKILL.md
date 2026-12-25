---
name: risk-aging-review
description: Use when risks are open, stale, missing owners, missing triggers, or need review before promoting a workflow or capability.
---

# Risk Aging Review

Open risks need review pressure without becoming bureaucracy.

## Workflow

1. Check each open risk for owner, trigger, mitigation, review date, and linked decision or experiment.
2. Classify as `accept`, `mitigate`, `watch`, `escalate`, or `close`.
3. If review evidence or an agreed date is absent/expired, identify the next observable trigger and actual owner. Propose a review date only under the existing project cadence/decision authority; do not invent a schedule, deadline or timer to fill the row.
4. Do not close risks merely because no incident has happened.

## Red Flags

- Provider/account access becomes default.
- Sample data is treated as real evidence.
- Completion claims lack verifier output.
- A local pilot silently becomes a production control plane.

## Existing register owner and closure evidence

For the full project risk template and its scoring/mitigation/contingency/closure choices, use the installed `risk-register` procedure rather than duplicate it here or create another register. This source retains its own review actions: `accept`, `mitigate`, `watch`, `escalate`, `close`. Use them only against the actual row/ID, current project rubric and named evidence.

- `accept` records an actual decision and its residual risk/trigger; it does not mean the hazard is gone or a task passed.
- `mitigate` records the verified mitigation and remaining exposure, not a proposed action marked done.
- `watch` needs a concrete observable trigger and accountable owner, not passive repeated polling.
- `escalate` drafts the exact decision/impact for the existing owner; it does not send a message or change a service/issue automatically.
- `close` needs evidence that the event cannot recur, an owner-approved policy transition or a linked realized issue. Keep continuing residual/recurrence risk visible; no new incident or a lower static score cannot close it.

Review current source, actual consumer/test acceptance and preserved rejected evidence. Freeze native/model/auth budgets; a review date alone does not reopen a failed experiment. Preserve existing IDs, historical acceptance and foreign work; unknown owner/probability/next date stays explicit. The register/issue/task remains the sole progress owner, and this Skill installs no framework, scheduler, memory or escalation hook.
