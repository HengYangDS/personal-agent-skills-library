---
name: owner-intent
description: Keep the owner's intent across long work — capture their words with the context they answered and a marked reading of the purpose, keep the record that hooks project into every prompt, check actions and reports against it, and close it item by item. Use when the owner sets a new goal, changes a boundary or scope, repeats an instruction, before an action that may cross a boundary, and when the work closes.
---

# Owner intent

The owner's words are evidence of what they want, not the whole of it. Keep a record that holds the words, what they answered, what they are for and how the items relate, and use it at the moments that matter.

## The record

One Markdown file per piece of work, for example `owner-words.md` in the work's notes. Each item is a `###` heading `ID · level · state` followed by up to five fields:

- **Words** — verbatim, with the time; never rewritten. Words relayed by another session are marked "relayed".
- **Context** — what they answered: the question, the report or the event just before.
- **Reading** — the purpose and the end state, and how to tell it is met; marked as inference with one word (几乎肯定, 很可能, 可能, 不太可能) and "not confirmed" until the owner confirms it.
- **Relations** — the parent goal; what the item governs, constrains or replaces; what holds it (a hook, a schedule, a gate, a file).
- **History** — dated entries for the item's opening and each change of its state, with the evidence: deferred (reason, until when), done (evidence) or replaced (by which item). Each entry says when something happened; the heading alone says what the state is now, and no field restates it.

Goals and constraints carry all five; a decision or a task with one clear reading carries Words, Relations and History. Levels: goal, constraint (holds until replaced), decision (not to reopen or re-offer), task (done once).

Precedence when items conflict: an item the owner has explicitly withdrawn or replaced no longer counts; among the rest, a decision not to reopen and any safety or credential boundary come first, then the later of two owner words, then goals over tasks. If two readings would still lead to different work, ask.

A hook builds a one-line-per-item projection of the active and deferred items for every prompt, after compaction and on resume; the file stays authoritative and the latest projection replaces earlier ones. If the session keeps a record but this turn has no projection, or the projection is older than the file, read the record before acting; if a boundary that matters to the next action is still unclear, pause that action and ask. Before an action an item touches, read the whole item and its relations, not only its projection line.

## Capture, when the owner speaks

1. Add the words verbatim with the time, then Context, Reading, Relations and History. Mark inference as inference.
2. Restate your reading to the owner when any of these holds: the item is a new goal; it changes the acceptance, authority or scope of an item already there; two readings lead to different work; or the owner repeats an instruction, which means the earlier handling failed them. The first and the last can be seen in the record (a new goal item; words matching an earlier item); the middle two are your judgement, so when unsure, restate. Restate at most three items in one reply, two sentences each, as 「我这样理解：……」 under 待你. Do not restate a single clear command.
3. Start the work that every reading allows at once; wait only for work that is hard to undo. No reply means "not confirmed (not objected to since …)", never "confirmed".
4. When the owner corrects a reading, change the Reading, keep the Words, and note the correction with its time.
5. When an item's state changes, change its heading and add the change to History with its time and evidence. When it is deferred or replaced, say so in the next report too, with the reason.

## Align, before acting and before reporting

- Before an action that is hard to reverse, belongs to another owner or touches credentials, name the item that allows it; if none does, ask. Such an action must pass the agent's own enforced gate (a permission prompt the agent cannot skip) or the owner's explicit confirmation; your own check or a dry run is preparation, not a gate.
- When the owner tightens a boundary in the middle of a task, including while tools are running, check every remaining step against it before the next action.
- Before a full report, give a second reader the draft, the reply form and the record. They check for items contradicted, missed or misread, and for the form. Fix what they find; without a second reader, check it yourself and say so.

## Close, when the work ends or the owner asks for closure

List every item with its state: done (evidence), deferred (reason, when, who) or replaced (by which). Put open items first in the report. Record lessons where the next agent will read them, and set a dated review when the work is a trial.

## What this skill does not do

It does not decide for the owner, rewrite their words, or replace a project's own specification: an OpenSpec change keeps a repository change's intent, and the record points to it.
