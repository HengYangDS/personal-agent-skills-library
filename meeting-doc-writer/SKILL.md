---
name: meeting-doc-writer
description: >-
  Prepare meeting briefs and agendas, or turn supplied notes/transcripts into
  accurate minutes and decision/action recaps with source-backed owners, dates,
  open questions, and follow-ups. Use for meeting documentation, not general
  research synthesis or automatic recording, invitations, task creation, or sending.
metadata:
  upstream-category: kumite-task
---

# Meeting Doc Writer

This complete maintained package is a same-task forward replacement from andreaswasita/copilot-cowork-dojo, commit `10605ba267c18dfd725a3507f4cf14b607a64e9a`. It retains the full meeting recap, recurring-series analysis, meeting preparation, citation and verification procedures, original MIT notice, publisher NOTICE and referenced Apache-2.0 attribution. Exact originals and reversible adaptations remain in provenance; this does not establish the former local card's historical ancestry.

## Select the requested meeting document

- For an upcoming meeting, read [the complete meeting-preparation procedure](references/meeting-prep.md) and produce the requested brief, timed agenda and pre-reads.
- For a recap or minutes, use the full workflow below. Decisions, Actions and Open is the default compact recap; preserve the user's chosen minutes/incident/status format, important context, risks, dissent and evidence rather than forcing every meeting into three sections.
- Use [the complete citation procedure](references/cite-your-sources.md) for source-backed facts and [the complete verification procedure](references/verify-before-send.md) before final delivery. The retained `assets/meeting-doc.md` is an optional starter, not authority to manufacture attendance, owners, dates or facts.
- Run series-health analysis only when the user requests it and supplies or authorizes the exact window. Do not collect transcripts, score colleagues or generate a second private report as a side effect of one recap.

Use complete supplied text or exact authorized artifacts through already available native readers. Obsidian, Microsoft 365, Copilot and connector names below are examples, not dependencies. The current agent performs the work. Preserve absent inputs and truncation as explicit gaps. A writing request does not authorize recording, invitations, publishing, sending, calendar changes, issue/task creation, memory ingestion or modifying the original notes. Return a complete document inline unless an exact writable destination is selected; after an authorized save, reread it through the same native owner.

Keep confirmed decisions separate from proposals, disagreement and unresolved questions. Retain exact source/date and timezone for ambiguous relative dates. An attendee list alone does not prove an action assignment, and an absent attendee can have an explicitly evidenced assignment; verify the source, mark missing owners/dates as unassigned or unspecified, and never silently assign them. Lead-time and length examples below are useful defaults, not deadlines or quotas that override the user's request.

Recaps that read like transcripts get ignored. Recaps with three sections — *Decisions*, *Actions*, *Open* — get acted on.

---

## Quick Reference

| Section | Format |
|---|---|
| Decisions | One line each · who decided · effective when |
| Actions | Owner · verb + artifact · due date |
| Open | Question · who answers · by when |

## When to Use

- Within 24h of any decision-making meeting.
- After steerco, board, project kickoff, customer call.
- Any meeting with assigned actions.

## How to Use

Apply the following extraction to the complete selected transcript or notes in the current task:

1. Extract **Decisions** — one line each, who decided, effective when.
2. Extract **Actions** — owner, action, due date. If an owner or deadline is missing, retain the action and flag the missing assignment; do not invent or drop it.
3. Extract **Open questions** — what's unresolved and who needs to answer.
4. Verify every owner against the explicit source assignment and available attendee/context records. Mark unsupported names or assignments unknown rather than inventing them.

Format the recap so it can be pasted into a Teams channel or email — no preamble, no "in this meeting we discussed."

## Examples

| Don't: Transcript-recap | Do: Decision-recap |
|---|---|
| "We discussed pricing and it was a long conversation…" | "**Decision**: Adopt option B pricing, effective Q4 (decided by SLT)." |
| "Action: look into pricing" | "**Action**: Maria — draft pricing FAQ for sales by Fri 11/14." |
| Recap pasted with attendee names invented | Owners verified against attendee list; unknowns flagged |
| 1500-word recap | 300-word recap with three sections |

## Critical Rules

- **Default compact recap: three sections.** Decisions · Actions · Open. Preserve a requested richer minutes or meeting format.
- **Every action: supported owner + verb + artifact + date.** Preserve missing fields explicitly; flag, do not assign.
- **Verify owners against the attendee list.** Most common hallucination.
- **Aim to prepare the recap within 24h.** Report stale or missing evidence; sending still requires explicit authorization.
- **No empty preamble.** Lead with supported decisions; if none were reached, state that clearly.

## Common Pitfalls

- Pasting the full transcript and calling it a recap.
- Vague actions ("look into pricing").
- Recaps you don't send within 24h.
- Decisions without an effective date.
- Mixing personal commentary into the decision lines.

## Anti-Patterns

- Pasting the full transcript and calling it a recap.
- Vague actions ("look into pricing"). Every action: verb + artifact + date.
- Recaps you don't send within 24h. Memory decays fast.
- Hallucinated owners.

## Verify Before Sending

- [ ] Each decision has decider + effective date.
- [ ] Each action has owner + verb + artifact + due date.
- [ ] Owners verified against attendee list.
- [ ] Open questions have an answerer + by-when.
- [ ] No transcript bloat.
- [ ] Recap prepared promptly; any authorized send separately verified, otherwise delivery remains an inline draft.

## Optional: Series Health Readout (recurring meetings)

For a recurring meeting (weekly leadership, sprint reviews, steerco, daily standup), the single-meeting recap misses the pattern. If the user requests analysis for an authorized cadence — for example monthly or every 4-6 occurrences — produce a *second*, private companion: a behavioral readout of the *series*, for the meeting owner only, never circulated. The recap reports what happened; the readout reports whether the meeting is working.

The method is borrowed from session-usage analysis and reframed for meetings: pick a window, measure where the time and the decisions actually went, and express each finding as a share of the whole so it is impossible to wave away.

1. **Set the window.** Decide the range before you read anything — last 4 weeks, last 6 occurrences, this quarter. State it on the readout. A finding without a window ("Priya talks a lot") is an opinion; a finding with one ("Priya held 48% of speaking time across the last 6 standups") is a measurement.

2. **Pull the signals** from the exact authorized transcripts in the window. Compute each from supported timestamps, identities and counts, not wording impressions; report numerator, denominator and missing observations. Do not infer speaking minutes from word counts. The following thresholds are review heuristics, not established causal or universal benchmarks:

   | Signal | What to measure | The threshold that earns a line |
   |---|---|---|
   | Speaking-time share | Each attendee's talk time as a % of the meeting | One voice over 50% in a group of 6+ |
   | Decision velocity | Decisions reached vs. agenda items, per occurrence | Below half the agenda closing, occurrence after occurrence |
   | Action carryover | Actions reopened/rolled from a prior occurrence as a % of all actions | Carryover above ~30% — the meeting assigns but does not land work |
   | Airtime vs. ownership | Who speaks most vs. who leaves with actions | High talk share, low action share (or the reverse) |
   | Filler / hedge density | Hedged commitments ("we should probably"), unanswered questions | A cluster on one recurring topic — a sign it is being avoided |
   | Time-to-first-decision | Minutes of the meeting before the first decision lands | Most of the meeting gone before anything is decided |

3. **Write the supported findings, each as one line, each a share of the whole.** Three to five is a useful default, not a quota; never fabricate a metric to fill it. Lead with the figure. Name the subject. Classify the line so the owner reads the shape at a glance — use plain-text labels, never colored dots or emoji:

   - `Concern:` waste or a worsening trend (the meeting is leaking time or not deciding).
   - `Healthy:` a signal that the meeting is working — say it so the owner keeps doing it.
   - `Context:` a neutral fact that frames the others.

   Example lines:
   - `Concern: 62% of the last 4 steercos closed under half the agenda - decisions are slipping to email.`
   - `Concern: one voice held 51% of airtime in a room of 7; two attendees spoke under 4% each.`
   - `Healthy: action carryover fell from 40% to 12% after owners were named in the recap.`
   - `Context: 9 of 11 decisions this month landed in the final 10 minutes - the meeting decides late.`

4. **Tie each concern to one concrete change.** A readout that only names problems is half a job. For every Concern, add one specific, testable adjustment pinned to the row it came from — the meeting analogue of an optimization tied to a specific line, not generic advice.
   - Don't: "Improve participation."
   - Do: "Airtime concentrated 51% on one voice -> pre-assign two agenda items to the quietest attendees next occurrence; recheck the split in 4 weeks."
   - Don't: "Be more decisive."
   - Do: "First decision lands at minute 38 -> move the decision item to the top of the agenda and timebox discussion to 10 minutes."

5. **Keep it private and coach the meeting, not the people.** This readout is for the owner to run a better meeting, never a scorecard pasted into a shared channel or used in a review. Keep names plus figures within the exact authorized private audience; aggregate when broader sharing is requested and preserve privacy boundaries. If a finding implicates one person, frame the fix as a structural change to the meeting, not a callout of the individual.

## Related

- [meeting-prep](references/meeting-prep.md), [decision-memo](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/decision-memo/SKILL.md), [status-update](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/status-update/SKILL.md)
- [planner-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/planner-connector/SKILL.md) — convert actions into Planner tasks
- [teams-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/teams-connector/SKILL.md), [outlook-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/outlook-connector/SKILL.md)
- [verify-before-send](references/verify-before-send.md)

Optional upstream Related links are source references, not installed dependencies or permission to invoke connectors. Use an already available native destination only when the user requested its effect.
