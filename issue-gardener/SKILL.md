---
name: issue-gardener
description: Use when triaging, deduplicating, refining, prioritizing or closing issues, backlog cards, bug reports or task lists, or drafting independently testable acceptance criteria. Not automatic tracker-write permission.
---

# Issue Gardener

Host adaptation (1 October 2026): preserves the complete `writing-issues` procedure from `riekelt/technical-writer` stable `v1.8.4`, commit `85e53729dd959a2795d593d6769068e342cf3486`, plus its full five-defect acceptance-check dependency and MIT notice. The former package UI metadata and explicit triage role remain; historical first authorship is not asserted.

For substantial document drafting, use the installed `technical-writing-architect` foundation for evidence and advisory style. Keep the requested tracker/schema/author policy authoritative; do not load a publisher ecosystem or create a second plan/log.

## Triage existing work

1. Read the exact issue, original symptoms, linked decisions, current source/runtime and potential duplicate items. Similar titles are not duplicate proof; missing tracker access is a named coverage limit.
2. Classify bug, feature, task, support, duplicate, stale, blocked or invalid from evidence. A completed mitigation does not prove a permanent fix, and no recent incident does not prove irrelevance.
3. Preserve the reporter's symptom and separate observed behavior, reproduction, hypothesis, expected contract and acceptance. Name the actual owner of each unresolved part, or mark it unassigned.
4. Propose priority from the tracker's current taxonomy and evidenced impact, urgency, risk and effort. Never invent a severity, priority, estimate, owner or decision merely to complete the template.
5. Draft or update the existing item at its authorized owner. Publishing, assigning, closing or creating a follow-up needs the exact tracker/identity/item/effect boundary; this Skill's selection grants none. Without authorized access, deliver the draft and mark unperformed actions. Preserve historical scope changes and follow current tracker policy rather than create a parallel work ledger.

## Overview

Core principle: **write issues so they survive without you.** State the outcome, include the acceptance check that decides Done, link the evidence behind every decision, and name the owner of every open part.

## When to invoke, and not

Invoke when writing or editing tracker items, filing a bug, splitting work into tickets, or writing acceptance criteria. Do NOT invoke for weighing alternatives: when an issue needs a design argued, that belongs to the existing approved design owner; the issue links the design doc and never inlines it. The full publisher writing procedure below complements the explicit triage mode above; it does not assign tracker workflow or priority on its own.

Read-first applies to the tracker: read up to two recent issues of the same type and match their conventions before drafting or an authorized update. When the tracker holds fewer, read what exists and proceed with a labeled draft rather than fabricate an example.

When the reporter is unavailable, draft with named gaps rather than inventing evidence or filing without authorization. Derive kind, audience, purpose and non-goals from the task; ask only when an unknown materially changes the result. Missing content details (a repro step, a log line, a prior-incident link) become explicitly owned open items inside the draft.

## The survives-without-you test

Every issue answers four questions a stranger will ask:

1. **What outcome?** The state of the world when this is done, not the steps to get there. Implementation belongs in the plan.
2. **What decides Done?** A concrete, independently testable acceptance check. "Handle errors appropriately" decides nothing; "a failed upload shows the retry banner and logs at WARN" does.
3. **What is the evidence?** Where a decision or constraint came from evidence, link the source: a repo path, a document, a URL.
4. **Who owns the open parts?** "Still needs investigation" without a name or role is a banned vague owner; name one or mark the field explicitly as unassigned.

## Issue types

One glossary per tracker, defined in one line each and used consistently:

| Type | Definition |
|---|---|
| Epic | A body of work; its description states the outcome and links the design doc |
| Story | Something with user-visible value, written from the user's seat |
| Task | Engineering work with no user-visible surface |
| Bug | A defect: current behavior contradicts intended behavior |
| Spike | A time-boxed investigation whose output is a decision, not code |

A spike's Done is the decision recorded (use the existing `decision-log` owner), never "looked into it".

A decision followed by a body of work fits two shapes: a spike first with the epic filed after the decision, or an epic whose first acceptance item is the accepted design doc. Both are valid; pick one and say which.

## Story and task skeleton

The issue description is the spec for what and why:

```markdown
**Problem / Why:** [the observable problem, from the reader's seat, with numbers where they exist]

**Outcome:** [the state of the world when done; not the steps]

**Acceptance:**
- [ ] [independently testable check]
- [ ] [another]

**Out of scope:** [what this issue deliberately does not cover]

**Open items:** [each with a named owner or role, or an explicit "unassigned"]

**Sources:** [repo paths, documents, measurements behind the above]
```

Apply the complete five vagueness defects in [`references/acceptance-checks.md`](references/acceptance-checks.md) to the acceptance list: an acceptance check that fails "what without how" or "no verifiable output" is not testable.

Gherkin-style given/when/then is an accepted format for acceptance checks when the team uses it; the same testability bar applies either way. INVEST (independent, negotiable, valuable, estimable, small, testable) works as a sizing check for stories: a story failing "small" or "testable" splits before it is filed.

## Bug report skeleton

Symptom first: the next reader arrives searching for the error.

```markdown
**Symptom:** [verbatim error string or observable misbehavior, searchable]

**Reproduction:** [numbered steps, one action each, from a clean state]

**Expected:** [what should happen, with the source that says so, or an explicit "no written source found" rather than a fabricated reference]
**Actual:** [what happens]

**Environment:** [version, platform, config that matters]

**Open items:** [each with a named owner or role, or an explicit "unassigned"]

**Suspected cause:** [only if investigated; labeled as hypothesis, never stated as fact]
```

The title carries the symptom, not the diagnosis: "duplicate reminders at reminder time", not "race condition in scheduler", unless the cause is verified.

## Rules

- **One home.** The issue owns what and why; the plan in the repo owns how. Never maintain two live copies.
- **Ticket keys.** Preserve functional tracker identifiers, references and the current project conventions; do not add delivery-status jargon to code, comments, test names or user-facing strings.
- **Verify state, preserve intended authority.** Self-reported issue status can go stale; compare current source/runtime evidence before relying on it. A source-consistent defect does not authorize rewriting intended acceptance or dismissing a user-reported symptom.
- **Append, do not rewrite.** Scope changes on an in-flight issue are dated appended notes, not silent edits. Follow current tracker policy for a reopen or follow-up; propose it before a new external item and avoid duplicating existing work.
- **Subtasks.** Coarse reviewable slices, not every micro-step; the micro-steps live in the plan.
- **Estimates.** Labeled as estimates, with what they depend on.
- **Closing an issue.** It records the reason, especially for won't-fix and duplicates.
