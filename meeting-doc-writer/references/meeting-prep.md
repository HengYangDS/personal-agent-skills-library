---
name: meeting-prep
metadata:
  upstream-category: kumite-task
description: >-
  Produce a brief, agenda, and pre-reads for an upcoming meeting from
  scattered context (prior decks, threads, emails, last meeting's recap).
  Use 24–48h before any meeting that warrants a decision. Triggers: "prep
  for tomorrow's meeting", "need a brief", "build the agenda", steerco prep.
---

# Meeting Prep

In this maintained package, perform this complete procedure on the user's exact supplied or authorized sources using already available native readers. Copilot and Microsoft 365 names are examples, not prerequisites. Existing destination and task owners remain authoritative. Preserve the requested output format and evidence boundaries; synthetic example values and `#` example links are not evidence. Optional upstream Related links do not imply installed connectors or permission to send, publish, collect more inputs, create tasks, or modify the source.

Adapt the brief, agenda, length and lead-time defaults to the actual meeting type and request. A status/alignment meeting is legitimate; identify its desired outcome rather than invent a decision-maker or forcing a decision. Collect only exact authorized context. Unsupported people, positions, deadlines and metrics remain unknown.

A great meeting is decided before it starts. Copilot is excellent at producing the prep that makes that possible.

---

## Quick Reference

| Output | Length | Purpose |
|---|---|---|
| Brief | ≤200 words | Situation · decisions needed · options · risks |
| Agenda | One line per item | Time budget · decision driven |
| Pre-reads | One sentence each | What to read · why · where |

## When to Use

- 24–48h before any decision-making meeting.
- Steerco, board, exec offsites, kickoffs.
- Recurring meetings where last week's recap and this week's data are the inputs.

## How to Use

1. Frame intent: meeting purpose, decisions needed, attendees, time budget.
2. Gather context: last 2–3 related artifacts (recap, deck, status).
3. Produce the following requested outputs in the current task:
   - **Brief** (≤200 words): situation, decisions to make, options on the table, risks.
   - **Agenda** with time budget per item and the decision each item drives.
   - **Pre-read list** with one-sentence summaries.
4. Verify owners and dates against source. Strip anything Copilot guessed.

## Examples

| Don't: Weak prep | Do: Strong prep |
|---|---|
| Agenda: "Q3 update · open discussion" | Agenda: "Q3 reforecast — decide approve/revise (15min) · top risk — decide accept/escalate (10min)" |
| Pre-reads: "see attached deck" | Pre-reads: "Deck (slide 4 = ask) · Risk register (rows 2,5,7) · Customer note (1 page)" |
| Brief mentions everyone | Brief names the decision-maker explicitly |
| Letting Copilot invent attendee positions | Strip; verify; ask if uncertain |

## Critical Rules

- **Every agenda item names its intended outcome.** For a decision-making meeting, identify the decision; for status, alignment or review, preserve that legitimate meeting purpose.
- **Pre-reads cap at 2 pages.** More = unread.
- **Verify attendee positions before stating them.** "Priya supports X" without source is a hallucination.
- **24–48h lead time.** Same-day prep gets skipped.

## Common Pitfalls

- Sending an agenda with no decisions on it.
- Pre-reads that are longer than the meeting.
- Letting Copilot invent attendee positions ("Priya supports X").
- Inviting more people than needed — every extra invitee dilutes the decision.
- No time budget per item -> agenda overruns.

## Anti-Patterns

- Sending an agenda with no decisions on it. That's a status meeting, not a working meeting.
- Pre-reads that are longer than the meeting. Cap at 2 pages.
- Letting Copilot invent attendee positions ("Priya supports X"). Strip and verify.
- Brief that buries the decision under context.

## Verify Before Sending

- [ ] Each agenda item has a decision and a time budget.
- [ ] Pre-reads ≤ 2 pages total.
- [ ] No invented attendee positions.
- [ ] Decision-maker named for each decision.
- [ ] Brief prepared for the actual lead time; only an explicitly authorized send can be reported as sent.

## Related

- [meeting-recap](../SKILL.md), [decision-memo](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/decision-memo/SKILL.md), [status-update](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/status-update/SKILL.md)
- [outlook-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/outlook-connector/SKILL.md), [teams-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/teams-connector/SKILL.md)
- [verify-before-send](verify-before-send.md)
