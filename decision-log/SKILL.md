---
name: decision-log
description: Use when recording durable engineering decisions, tradeoffs, accepted or rejected options, authority boundaries, or workstation policy conclusions.
---

# Decision Log

Capture a decision so later work can reuse its reasoning without replaying the whole discussion.

## Workflow

1. State the decision in one sentence.
2. Record the owner, context, constraints, options, and evidence.
3. Explain why each material option was accepted or rejected.
4. Record consequences, follow-up triggers, expiry conditions, and reversibility.
5. Save or report it in the user's requested durable authority.

## Rules

- Separate the decision from implementation status.
- Include evidence paths or links when available.
- Mark unresolved questions and explicit conditions for revisiting the decision.
- Do not invent consensus.

## Durable record minimum

Use this order when the user has not supplied a format:

```markdown
# Decision: <one-sentence conclusion>

- Date / owner:
- Status: proposed | accepted | superseded | expired
- Context and constraints:
- Options considered:
- Decision and rationale:
- Evidence:
- Consequences and follow-up:
- Revisit trigger / expiry / reversibility:
- Authority and scope boundary:
```

Do not write to a durable system unless the user or its owning workflow has
authorized that write. Otherwise return the completed record and the intended
authority location.

Read [`references/operating-contract.md`](references/operating-contract.md) when the decision is high-impact, contested, temporary, or must survive a handoff.
