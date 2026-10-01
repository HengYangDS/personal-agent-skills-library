---
name: technical-writing-architect
description: Use when writing, restructuring or revising technical documents, architecture notes, README files, reference guides or runbooks. Not for unrelated chat, automatic policy edits or restyling approved prose.
---

# Technical Writing Architect

Host adaptation (1 October 2026): retains the complete `technical-writing` procedure and full truth/style references from `riekelt/technical-writer` stable `v1.8.4`, commit `85e53729dd959a2795d593d6769068e342cf3486`, with its MIT notice. The complete sibling prose-review procedure is in-package; the former local template/UI metadata remain. Invocation, authority, default style, carrier and effect rules are adapted below.

Resolve the requested document, audience, exact source/installed state and current project-local policy first. Do not create policy, memory, review logs, documentation trees or another progress ledger unless the task and existing owner require them. Style guidance is advisory under the author, schema and repository conventions; source truth, intended commitments and historical evidence remain distinct. Writing is not permission to publish, log in, run unrelated code or capture images.

## Overview

House style for technical documents. The rules are in English; documents keep their own language: a Dutch document is written and reviewed in Dutch. The structural and truth rules apply in any language; the vocabulary lists in `references/style.md` are English-specific and other languages carry their own. Core principle: **a document states current, verified behavior, conclusion first, with every claim traceable to a source, and every fact living in exactly one place.** A thin document beats an overstated one.

These rules govern documents, not chat replies. Length and section rules apply to running prose, not to reference lists like this file.

## When to invoke

Load this skill for any technical prose, then the matching document-type skill on top. These are routing hints, not a requirement to install or load every sibling. Use only a current available task-relevant consumer; otherwise perform a bounded check and disclose the missing specialist.

Use the existing task/project instruction owner for requested invocation policy. Do not edit memory or CLAUDE.md merely because documentation is frequent.

| The task is | Also load |
|---|---|
| A proposal, RFC, design doc, spec, or migration plan | `analysis-memo-writer` |
| Recording a decision, an ADR, a decision log entry | `decision-log` |
| A changelog entry, release notes, "what shipped" | `changelog-miner or release-notes` |
| A runbook, setup guide, procedure, troubleshooting entry | `incident-runbook for incidents; otherwise the existing document owner` |
| A tracker item: epic, story, task, bug report, spike, acceptance criteria | `issue-gardener` |
| A migration or deprecation guide | `incident-runbook for incidents; otherwise the existing document owner` |
| A postmortem, incident report, root-cause analysis | `incident-runbook` |
| Documenting an existing, under-documented system; regrounding stale docs against code | `docs-whisperer` |
| A process, lifecycle, or interaction diagram; drawing business logic | `mermaid-design-review or archify only for requested diagrams` |
| An API reference: endpoints, message payloads, DTOs, CLI commands, file formats, webhooks | `docs-whisperer contract reference` |
| Reviewing or rewriting someone else's text; the final pass before delivering any document | `references/reviewing-technical-prose.md` |

## Non-goals

- Does not govern marketing copy, social posts, or UI microcopy; only the truth rules in `references/truth.md` still bind those.
- Does not decide content: what is true comes from the sources, not from the style.
- Does not license restyling existing documents that follow their own conventions; apply the precedence rules below.
- Does not yield to a request to make a document "punchy", "compelling", or "persuasive": the numbers persuade, the register stays plain.

## Mandatory checkpoint before drafting

Before drafting a new document or substantial section, derive and state in working notes:

`Kind: <normative|descriptive|historical|runbook|reference> | Audience: <who> | Purpose: <the verb the reader must accomplish> | Non-goals: <what this deliberately does not cover>`

Fill the fields from the request, sources, and repository context. State a safe assumption and continue when it does not materially change the result. Ask only when an unknown would change the audience, substance, or scope. Never invent a fact to complete the checkpoint; do not insert the checkpoint into the finished document unless its schema requires it.

## Read first, then write

Before writing a line:

1. Read up to two comparable documents in the same directory; adopt their structure, tone, and conventions. When fewer than two comparable documents exist, read every available example, then use repository-level conventions. Do not block because the directory is new.
2. Check for a `README.md` that indexes the documents. If it exists, add the new document to it.
3. Check whether the topic already lives somewhere. Extending the owner is almost always better than starting a rival document beside it.

## Rule precedence

When instructions conflict, apply them in this order:

1. Current user/system authorization and explicit project-local authority policy.
2. Truth, safety, intended-commitment and historical-integrity boundaries.
3. The requested artifact schema, document type and directory conventions.
4. Relevant shared grounding checks below.
5. Advisory style preferences in `references/style.md`.

Existing practice controls only choices that a higher rule does not settle. It cannot weaken sourcing, rewrite accepted history, or represent unverified work as shipped. A task-specific convention should name its scope without overriding current host/project authority.

An author's stated style choice outranks advisory house preferences; current higher-priority policy and factual evidence still bind. When the author says leave my voice alone, the style pass stops; truth, safety, and history stay binding whoever objects.

## Classify the document before editing it

The edit rule differs per kind. "Update docs to match code" is actively wrong for two of the five.

| Kind | Examples | Edit rule |
|---|---|---|
| Normative | architecture principles, contracts, style guides | If code violates the contract, do NOT water the contract down; record the violation. Change intent only when the current task/policy authorizes the commitment amendment; code alone does not grant that permission. |
| Descriptive | flows, component docs, state machines | Describe the exact requested source or installed behavior, naming which was checked. Do not infer running behavior solely from source names. |
| Historical | changelogs, old specs, decision logs, applied migrations | Never rewrite history. Flag discrepancies; supersede with a new entry. |
| Runbook | operations, troubleshooting, release procedures | Separate executed steps and results from proposed or untested steps; do not execute risky operations just to make documentation look verified. |
| Reference | API docs, config references, indexes | Cover every public item in the selected scope; generated schema owns shape tables. Report unknown defaults and compare documented coverage with an observed denominator. |

If an entire document describes something deleted, do not delete the file: mark it obsolete with a one-line banner ("> NOTE: describes removed component X; see Y") and leave the removal to the owner.

## Grounding and style checks

Grounding binds the selected task. Publisher house-style checks below are advisory unless the artifact owner explicitly requires them:

- Prefer punctuation that reads naturally for the author and language. Do not reject an otherwise accurate document only for an em dash, en dash or house-style punctuation choice.
- Keep descriptive behavior apart from delivery history. Retain a requested changelog, dated evidence or freshness field when its native schema requires it; do not add a parallel status history.
- **No delivery history as narrative status in prose, comments, names, or strings**: no phases, task IDs, ticket keys, SHAs, or plan references that merely describe how work was delivered. A pinned commit may appear solely as claim evidence. Ticket keys may appear as functional metadata in tracker records, commit messages, planning documents, and citations; never in code comments or user-facing content.
- **Never state as fact what you cannot trace** to code at a cited path, a pinned commit, a test, a document, or a primary source. A plausible guess presented as fact is worse than "the source says nothing about this." See `references/truth.md`.
- **One fact, one home.** Everything else links to the owner. A summary may route, never decide: when an index and its source disagree, the source wins and the index is the bug.
- **Accepted decisions and applied migrations are immutable.** Corrections are new dated entries, never edits to history.
- Match existing heading conventions; sentence case is a useful default, not permission to restyle the whole document.

## Workflow

1. **Read first** (above), and classify the document.
2. **Declare before drafting**: fill the checkpoint above (kind, audience, purpose, non-goals).
3. **Draft conclusion-first** at every level: document, chapter, paragraph. No run-up, no context paragraphs before the outcome. Each chapter opens with what came out of it, not how it was approached.
4. **Ground every claim** and label its confidence: `references/truth.md`.
5. **Style pass** over sentences, words, headings, and the banned-constructions list: `references/style.md`.
6. **Verify before delivery**: read [`references/reviewing-technical-prose.md`](references/reviewing-technical-prose.md) for the full checklist. Check references by actually following them; distinguish self-review from independent review. Use `assets/technical-doc.md` only when that existing template fits the requested output.

## Audience

Know who you write for before starting. Not "users": the actual person, where they are, and the verb they must accomplish.

| Reader | What they need |
|---|---|
| Developers | The why behind the choice, and what changes about their work tomorrow |
| Tech leads / architects | Trade-offs, alternatives, long-term consequences |
| Management / product owner | What it yields, what it costs, which risks |
| External parties | No internal team names or jargon without explanation |

Several groups at once: the summary reads for the broadest group, the rest may deepen. A phrase that would need a footnote needs rewriting, not a footnote.

## Common mistakes

- Starting at the solution. First the problem, then the proposal.
- Documenting what the code already shows. Documents own reasoning, constraints, invariants, and alternatives; the code owns the what.
- Unverifiable claims: "faster", "better" without a number or source. Add the number or cut the claim.
- Filling a gap with a plausible guess instead of naming the gap.
- Vague owners: "this still needs investigation" without a name or role.
- Listing only benefits. Every proposal names its costs.
- Silently trimming, reordering for emphasis, or restyling a host document during an edit pass. Edits are surgical: preserve voice, structure, numbering, and IDs.
- A document past roughly 800 lines of prose: split it and let the main document link to the parts.
