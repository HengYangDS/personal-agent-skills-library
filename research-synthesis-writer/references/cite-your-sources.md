---
name: cite-your-sources
metadata:
  upstream-category: kata
description: >-
  Every factual claim in a Copilot-assisted deliverable links to a file,
  message, URL, or named source the reader can open. Use whenever you produce
  research, analysis, recaps, or any document that informs a decision.
  Triggers: any quoted number, named individual, "per the…", "according to…",
  Copilot summaries.
---

# Cite Your Sources

In this maintained package, perform this complete procedure on the user's exact supplied or authorized sources using already available native readers. Copilot and Microsoft 365 names are examples, not prerequisites. Existing destination and task owners remain authoritative. Preserve the requested output format and evidence boundaries; synthetic example values and `#` example links are not evidence. Optional upstream Related links do not imply installed connectors or permission to send, publish, collect more inputs, create tasks, or modify the source.

Use the exact citation format required by the user or destination; inline links are a useful default, not a prohibition on footnotes. Cite a person's actual words or supported assignment, not merely their identity card. An unavailable or audience-restricted source is a disclosed access limit, not a successful link check. Do not widen access or copy sensitive content to make a citation public.

Citations are how trust scales. Without them, every reader has to re-do your work to believe you.

---

## Quick Reference

| Claim type | Citation form |
|---|---|
| A number | Link to the cell / row / report section |
| A quote | Link to the message / page / minute-mark, with verbatim text |
| A decision | Link to the decision record / meeting minute |
| A person's view | Link to where they wrote / said it |
| A synthesis | Label as "Synthesis:" + link to the matrix / sources |
| Public fact | Link to the canonical source (not a Copilot summary of it) |

## When to Use

- Research syntheses, briefs, decision memos, recaps, audit responses.
- Any number or quote that didn't come from your own head.
- Any time you used Copilot to summarize or extract — link the source it summarized.
- Anything cross-team or external — your reader's tolerance for "trust me" is zero.

## How to Use

- Inline links to the actual artifact (file, Loop, Teams thread, URL). Not "per the deck" — link the deck.
- For claims about named individuals, link where they actually wrote or said it or where the assignment was explicitly recorded; a person card alone is not that evidence.
- For numbers, link the report cell or the row, not just the workbook.
- For Copilot-generated paragraphs, ask Copilot to list the sources it used and verify each before keeping the paragraph.

## Examples

| Don't: Vague | Do: Cited |
|---|---|
| "Per recent analysis, churn is up." | "Q3 churn was 4.1% ([SaaS metrics workbook -> Q3 tab](#))." |
| "Legal said it's fine." | "Per [Priya's note in #project-helios](#), legal review concludes Friday." |
| "The deck shows growth in EMEA." | "EMEA grew 18% YoY ([Q3 board deck -> slide 7](#))." |
| "According to the report…" | "Per [Q3 risk register, row 14](#), the OFAC review is the top risk." |

## Critical Rules

- **Link the artifact, not the summary.** Don't cite Copilot — cite what Copilot read.
- **Keep citations easy to follow.** Default to inline links; honor the destination's required footnote/reference format.
- **Numbers cite to the cell.** Workbook-level citation is too coarse.
- **Synthesis claims are labeled.** "Synthesis:" tells the reader this is your inference.
- **If you can't cite it, cut it or downgrade to an open question.**

## Common Pitfalls

- Citing the prompt instead of the source.
- Citing a doc the audience can't open (different SharePoint site, different tenant).
- Trusting Copilot's invented "according to..." attributions.
- Linking to the file but not the section / cell / minute mark.
- Citation-by-vibe ("per recent analysis") — useless.

## Anti-Patterns

- "Per recent analysis" — useless. Which analysis. Where.
- Citing the prompt instead of the source. Copilot is not a source.
- Trusting Copilot's invented "according to..." attributions. Verify or strip.
- Citations that readers cannot trace to the relevant claim. Inline links are a useful default; required footnotes remain valid.

## Verify Before Citing

- [ ] Every link opens for the target audience.
- [ ] Numbers cite the cell / row, not just the workbook.
- [ ] Quotes are verbatim from the source.
- [ ] Person attributions point to where the person actually said it.
- [ ] Synthesis claims labeled and reproducible from the matrix.

## Related

- [verify-before-send](verify-before-send.md), [research-synthesis](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/research-synthesis/SKILL.md)
- [reviewing-output](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/reviewing-output/SKILL.md)
- [protect-sensitive-info](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/protect-sensitive-info/SKILL.md) — make sure the cited source is appropriate to share
