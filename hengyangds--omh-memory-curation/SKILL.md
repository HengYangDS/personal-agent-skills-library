---
name: omh-memory-curation
description: Use when admitting, reviewing, correcting or pruning OMH memory records.
---

# OMH Memory Curation

Companion to the generated `omh-routing` skill, which OMH re-renders and so cannot carry a
patch. This covers only the review-and-admission loop that every OMH capture goes through.

OMH durable memory is review-first: a capture lands as a candidate, and only an explicit
approve puts it in `approved_records`, where later sessions recall it as fact. A stale or
duplicated approval keeps misleading every session until someone retires it; a pending
candidate informs nobody. Leaving the queue unread is the worst of both — a backlog means
nothing the session learned ever lands.

## Two surfaces, and which one owns the queue

The `omh_memory` plugin tool and the `omh` CLI split this work, and reaching for the wrong one
is the first thing that fails:

- **`omh_memory`** (a tool call) captures, demotes, recalls, and closes out an *already
  approved* record (`confirm`, `correct`, `retire`). These take a `record_id`.
- **The approval queue** is the CLI, `command -v omh` → `/opt/homebrew/bin/omh`. Review and
  decide there: `omh memory review`, `omh memory approve|reject`.

A `cand_…` candidate id is not a `record_id`. Handing one to the plugin tool answers
`record_not_found` and changes nothing — read the queue through the CLI instead of guessing
which action name the tool has. `omh memory review` prints one JSON object with `cards[]`
(`candidate_id`, `review_revision`, `record_type`, `scope`, `summary`, and sometimes **no**
`subject`) and a top-level `pending_count`; scripting over it needs `.get("subject")` rather
than direct indexing.

## Capture

`omh_memory(action="capture", summary=..., record_type=..., scope=..., tags=[...])`. One fact
per call, one or two sentences, absolute dates. `scope="user"` for whole-host facts, project
scope when a repository is identified. Never capture secrets, raw logs, transcripts or task
progress.

Capture returns `pending_review` even when the card reads as safe. Report it as waiting for
review, never as remembered.

## The loop

1. **Capture** as above; `status: pending_review` plus a `candidate_id` is the normal result,
   not an error. A busy review queue is signal, not noise.
2. **Review**: `omh memory review` returns JSON — `cards`, each with `candidate_id` and
   `review_revision`, plus `pending_count`. One object per card carrying a full summary makes
   the reply large enough to swamp a context, so save it and read fields back out instead of
   echoing it:

   ```bash
   omh memory review > "$SCRATCH/rev.json"
   jq -r '"pending: \(.pending_count)", (.cards[] | "\(.candidate_id) \(.review_revision) \(.safety.status) \(.summary[0:140])")' "$SCRATCH/rev.json"
   ```

   Keep the revision beside the id in that output: the decide step needs both, and re-reading
   the queue to recover a revision costs another full dump.
3. **Decide** with the revision the card showed:
   - `omh memory approve <id> --candidate-revision <rev> --approved-by "<who> <date>"`
   - `omh memory reject <id> --candidate-revision <rev> --rejected-by ... --reason "..."`
   - `omh memory review --candidate <id>` returns one card for its current revision.

   `--candidate-revision` is required. Approval refuses when the stored candidate has moved,
   so read the revision from the card in the same batch as the write, not from an earlier turn.
   The revision belongs to the *candidate*, never to the record it replaces: a card carrying
   `correction_of` / `derived_from` is approved with its own `review_revision`, and approving
   it supersedes that target on its own (`supersession.state: superseded`) — do not retire the
   old record afterwards as well.
4. **Correct, do not duplicate**: `correct` stages a replacement candidate and keeps the old
   revision active until the replacement is approved. Capturing a second near-identical record
   leaves two conflicting sources.
5. **Batch one review into one command.** Each `omh memory` write is a terminal command that
   raises its own confirmation prompt, and one prompt that times out cancels that command. A
   per-card loop costs a prompt per card and loses the batch when one lapses; a single command
   carrying every approve and reject asks the owner once and applies them all. Prefer one
   `clarify` question over a prompt per card. One shell command carrying an approve per card,
   each with the revision its own card showed, settles a whole queue in one pass:
   `omh memory approve A --candidate-revision rA --approved-by "…"; omh memory approve B …`.
   Print only `decision` and a subject per line — the full reply is a large JSON record body
   and reading it back into context costs more than the decision it announces.
6. **Verify the queue**: re-read `pending_count` after deciding. `0` is the proof; a printed
   approval line alone is not.

## Judging a candidate

Verify each card against current state before approving. A card records what was said on its
date and the value may have moved since, so read the owning file or tool for the fact it
claims, and re-read rather than trusting an earlier turn.

- **Reject** a card whose claim a later change replaced, whose subject no longer exists, or
  which duplicates a record at another scope. Attach a reason that names the evidence, so a
  later session can tell "superseded" from "never true" — the rejection is also what stops the
  same stale claim being re-captured.
- **Correct** a card that is right in part and stale in part rather than rejecting it; the
  surviving half is worth keeping.
- **A recorded premise can be wrong even though it was recorded confidently.** "X was disabled
  and needs consent to restore" may rest on a switch that was never set, with a default
  supplying the behaviour. Re-check the mechanism before trusting the premise.
- **A card the tool marks unsafe cannot be judged at all.** When `safety.status` is anything
  but `safe`, the summary arrives as `[redacted]` and `review_reasons` names the trigger, so
  approving means approving text nobody has read. Do not approve it, do not reword it into a
  fresh capture to slip past the flag, and do not delete it to tidy the count: leave it
  pending and name it to the owner as the one item you could not evaluate, with what you know
  (the trigger and the subject if present) and what you do not.
- A corrected or recaptured fact re-enters review as a new candidate. Approve it in the same
  pass when the owner's instruction already covered it, rather than leaving a fresh pending
  item behind.

## Hermes memory: demote and prune

`omh_memory(action="demote", entry_sha256=<12+ hex prefix>)` copies one Hermes MEMORY.md entry
into OMH as a candidate, and is itself `pending_review`.

1. `omh_memory(action="status")` lists `already_in_hermes` with a `similarity`. `1.0` means OMH
   already holds that entry verbatim, which is the evidence that removing the Hermes copy loses
   nothing. Do not remove on a partial match.
2. Remove the Hermes entry only after the demote reports `demoted` or `already_covered`. A
   `pending_review` demote has not copied anything yet — and because it lands in the *same*
   approval queue as a card (often with no `subject`), the storage is not freed until that card
   is approved through the CLI. Two consequences worth saying out loud to the owner: the
   consolidation that asked for the demote is satisfied by a copy that is still unapproved, and
   approving the demote under a full budget is what actually buys the headroom back. Reporting
   "demoted" while the card sits unapproved overstates how much room appeared.
3. Hermes memory has a hard character budget and reports its own usage. Judge overage by that
   reported character count, never by `wc -c`: the file is UTF-8, so a memory that fits can
   still measure well above its cap in bytes. An add that would overflow is rejected whole,
   and the fix is one batch that trims or merges stale entries and adds together — not a
   skipped save.

When an OMH record is what proves a Hermes entry stale, correct or retire the record rather
than editing history: `omh_memory(action="correct", record_id=..., summary=...)` or
`action="retire", reason=...`.

## Report

One short line: what was approved, what was rejected and why, and the resulting pending count.
Name the reversal — `retire` for an approved record, capturing again for a rejected one.

A queue does not always reach 0, and `pending_count: 0` is not the only honest ending: an
unsafe card stays pending by design. Report the count with how many of those you cannot
evaluate, rather than trimming or approving them to produce a clean number.
