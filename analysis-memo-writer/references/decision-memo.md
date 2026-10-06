# Decision Memo — Complete Maintained Publisher Procedure

Source: Andreas Wasita, copilot-cowork-dojo, commit 10605ba267c18dfd725a3507f4cf14b607a64e9a. The full MIT notice is included in this package. The versioned original and exact patch preserve all upstream sections; only length/option recommendations, host-neutral invocation wording and optional source links are adapted.

Use the user's requested length and actual meaningful options. A one-page memo, forty-word summary and three-option/risk shortlist are editorial defaults, not ceilings or authority to invent a third option or discard important evidence. The decision and audience select the format; sources must justify claimed costs and risks. This reference does not install its optional related capabilities, obtain approvals, contact a decision-maker or publish the result.

## Full decision procedure

---
name: decision-memo
category: kumite-task
description: >-
  Produce a one-page decision memo: context, options, recommendation,
  risks, ask. Use when you need a leader to make or ratify a decision
  asynchronously. Triggers: "draft a decision memo", "we need a one-pager
  for X", async approval, exec ratification.
---

# Decision Memo

The format that turns 30-minute meetings into 5-minute approvals.

---

## Quick Reference (the structure)

| Section | Length | Purpose |
|---|---|---|
| Title | One line | Decision needed |
| TL;DR | ≤40 words | Recommendation + why |
| Context | 2–4 sentences | Why now |
| Options | 3 max | Pros · cons · cost |
| Recommendation | One option | Why this one |
| Risks & mitigations | 3 max | Top risks + mitigation |
| Ask | One line | What you need + by when |

## When to Use

- Async decision needed from an exec or sponsor.
- Decision worth recording (will be referenced later).
- Trade-off where options need to be visible before the choice.

## How to Use

Use the following structure when it fits the actual audience and requested decision:

```
TITLE — <decision needed>
TL;DR (≤40 words): recommendation + why
Context: <2–4 sentences>
Options: <3 max, each with pros / cons / cost>
Recommendation: <which option, why>
Risks & mitigations: <3 max>
Ask: <what you need from the reader, by when>
```

Prefer one page for routine asynchronous decisions; use the requested length when the decision requires more evidence or options.

## Examples

| Don't: Memo failure | Do: Memo success |
|---|---|
| "Let me know your thoughts." | "Ask: approve option B by Fri 11/14 EOD." |
| Two options where one is a strawman | Three real options with honest trade-offs |
| Recommendation buried after 3 pages | TL;DR on line 1; recommendation in TL;DR |
| Risks: "execution risk, market risk" | Risks: "vendor lock-in (mitigation: 2-year exit clause)" |

## Critical Rules

- **Respect the requested scope and length.** A routine memo can fit one page; a complex decision may require a longer body or cited supporting material.
- **Recommendation in the TL;DR.** Don't make the reader hunt.
- **Keep the real options visible.** Three is a useful shortlist, not a required count or ceiling; do not invent an option or hide a material alternative.
- **Ask is specific and timed.** "Approve by Friday EOD" beats "thoughts?"
- **Risks have mitigations.** Naked risks are noise.

## Common Pitfalls

- Two-option memos where one option is a strawman.
- Recommendations buried after three pages of context.
- "Let me know your thoughts" — non-ask.
- Risks listed without mitigations.
- Cost stated for one option but not others.

## Anti-Patterns

- Two-option memos where one option is a strawman.
- Recommendations buried after three pages of context.
- "Let me know your thoughts." Specify the decision you need.
- Length unrelated to the decision or requested scope.

## Verify Before Sending

- [ ] Requested length and scope are satisfied; a routine memo is concise.
- [ ] TL;DR has the recommendation.
- [ ] Actual meaningful options each have evidence-grounded pros / cons / cost.
- [ ] Risks have mitigations.
- [ ] Ask names the action and the by-when.
- [ ] Decision-maker named.
- [ ] Sources cited for cost / risk figures.

## Related

- [research-synthesis](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/research-synthesis/SKILL.md), [meeting-prep](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/meeting-prep/SKILL.md)
- [word-authoring](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/word-authoring/SKILL.md), [confluence-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/confluence-connector/SKILL.md)
- [verify-before-send](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/verify-before-send/SKILL.md), [shipping-the-deliverable](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/shipping-the-deliverable/SKILL.md)
