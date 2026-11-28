---
name: grill-me
description: >
  Use when the user asks to be grilled, says "grill me", "不明白就问",
  "clarify first", or wants a plan, decision, design, or requirement
  stress-tested before action. Resolve material uncertainty one decision at a
  time; investigate discoverable facts before asking the user.
---

# Grill Me

Host source integration (6 October 2026): the complete Matt Pocock interview
method from stable `mattpocock/skills` v1.3.2 is included below. The original
`grill-me` publisher entry is an intentionally manual-only wrapper around
`grilling`; this existing package is a self-contained, source-mapped adaptation,
not that isolated wrapper or proof of its historical ancestry. Existing
invocation metadata and consumer selections are unchanged.

Keep the host workflow below for one-question pacing and settled decisions.
The full publisher method describes multi-question rounds; on this host, ask
one ready frontier decision per turn as its official guide permits. Use the
available native tools for discoverable facts; delegate only when the current
task explicitly authorizes it. For a deliberate interview, wait for confirmation
of shared understanding before acting; do not manufacture a new interview
for already-authorized clear, reversible work.

Turn ambiguity into shared understanding without performative questioning.

## Workflow

1. Identify whether the uncertainty is factual, a user decision, or neither.
2. Resolve discoverable facts from the available context, files, tools, and
   authoritative sources before asking.
3. For each material user decision, ask **one concise question at a time**.
   Include the recommended answer, the trade-off, and the consequence of each
   viable choice. Wait for the answer before continuing to the next branch.
4. Do not begin irreversible, externally visible, costly, or broad-scope work
   while a material decision is unresolved. Restate the shared understanding
   before acting.
5. For a clear, low-risk, reversible action, proceed without a ritual question;
   state any assumption briefly.

## Rules

- Treat explicit user decisions and repository authority as settled; do not
  re-ask them.
- Do not ask for facts that can be inspected or verified.
- Do not bundle questions: one decision per turn.
- Do not use uncertainty as a reason to stall. Take immediate safe containment
  or preservation actions when needed, then surface the decision.
- When the user explicitly says "grill me", explore the meaningful decision
  tree until the stopping criterion, success measure, constraints, ownership,
  and rollback boundary are clear.
- If no material uncertainty remains, say so and proceed.

## Complete publisher interview method

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Complete publisher guides

- [Grill Me: fit, limits, stateless use and one-question pacing](references/grill-me-guide.md)
- [Grilling: the complete frontier method and related workflows](references/grilling-guide.md)

The linked publisher examples describe other optional skills; they are not
installed dependencies or authorization to start their workflows. This package
contains its entire required interview method. Preserve its [MIT license](LICENSE)
and the full immutable originals and adaptation maps under the source repository's
`provenance/grill-me` owner.
