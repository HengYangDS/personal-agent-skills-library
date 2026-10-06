---
name: research-synthesis-writer
metadata:
  upstream-category: kumite-task
description: Synthesize multiple sources into evidence-grounded research briefs, literature reviews, technology or market scans, and due-diligence conclusions. Use when comparing findings, building a source matrix, explaining disagreement, or deriving implications; not for meeting minutes or a single-document summary.
---

# Research Synthesis

Host integration: this entry retains the complete `andreaswasita/copilot-cowork-dojo` research-synthesis pipeline, examples, citation discipline and verification at immutable commit `10605ba267c18dfd725a3507f4cf14b607a64e9a`. Full citation and verification procedures are shipped in-package. Microsoft 365 and Copilot references are examples, not prerequisites; use already available native readers on the user's supplied or authorized material. The original local UI metadata and research template are unchanged. This is a licensed forward source replacement, not a claim about the former card's historical ancestry.

## Define the question and evidence boundary

Before extracting, identify the question, reader, decision context, desired output, source scope, freshness requirement, and what could change the conclusion. Resolve a consequential missing scope rather than silently changing the research question. Prefer relevant primary evidence; record publication date separately from observation date, methodology, population, constraints, author interests, inclusion/exclusion, and access limits. Do not count copied reports or shared datasets as independent confirmation.

The publisher's three-to-ten-source range is a useful starting example, not permission to fabricate sources or an arbitrary cap. Work with the admitted material; fewer sources limit triangulation, and a larger literature corpus can be grouped transparently without losing traceable source records. Current, version-sensitive or high-stakes claims require an authorized current check. Supplied historical claims remain dated historical evidence, not present-tense external state.

Choose the output mode that fits the request. A decision-support brief closes with a warranted recommendation. A literature review or exploratory scan can close with a bounded conclusion, evidence gap, justified no-change decision, or next test; do not force an action or artificial consensus when evidence does not support one. Synthesis adds an explicit analytical conclusion instead of merely repeating each source.

Use the original [research brief template](assets/research-brief.md) when helpful, not as a rigid substitute for the user's format. Read the complete [citation procedure](references/cite-your-sources.md) when producing factual claims and the complete [verification procedure](references/verify-before-send.md) before delivery. Neither route authorizes recording, new accounts/connectors, sending, publication, task creation, or memory writes.

Synthesis ≠ summary. A synthesis takes a position. A summary repeats.

---

## Quick Reference (the synthesis pipeline)

| Step | Output |
|---|---|
| 1. List sources | All admitted sources named; 3–10 is a useful initial range |
| 2. Extract per source | Claim · evidence · date · confidence |
| 3. Synthesis matrix | Rows = themes, cols = sources, cells = each source's view |
| 4. Synthesis paragraph | Where they agree, disagree, contradict |
| 5. So-what | What the reader should *do* differently |

## When to Use

- Competitive analyses, market scans, policy reviews, due-diligence.
- When multiple sources need a coherent, evidence-bounded point of view.
- When a brief, scan or literature review needs an analytical conclusion rather than serial summaries; decision-support requests also need a warranted recommendation.

## How to Use

1. List admitted sources up front (3–10 is a useful starting range, not a requirement or maximum).
2. Use the available native reader or assistant to extract, *per source*: claim, evidence, date, confidence. Retain method, context and limits; mark missing fields instead of filling them in.
3. Build the **synthesis matrix**: rows = themes, cols = sources, cells = what each source says, with exact evidence locations. Distinguish silence from disagreement, missing data from a negative result, and primary evidence from repeated claims. Split incompatible populations, time windows, units and methods before comparing.
4. Write the **synthesis paragraph**: where do sources agree, disagree, contradict? Explain method/time/scope differences and dependent evidence rather than averaging incompatible claims; preserve minority findings, uncertainty and local applicability.
5. State the **so-what**: the warranted decision, implication or next test. Separate fact, source interpretation, cross-source inference, recommendation, local adaptation and unresolved speculation; include what evidence would change the conclusion.

Every claim in the final output cites which source supports it.

## Examples

| Don't: Summary masquerading as synthesis | Do: Real synthesis |
|---|---|
| "All four reports agree growth is slowing." | "Reports A, B agree on slowing; C disagrees citing different methodology; synthesis: directionally slowing, magnitude contested." |
| No so-what | "So-what: hold off the Q4 expansion plan until the C methodology is replicated." |
| No matrix; conclusions invented | Matrix attached; every cell traceable |
| Skipping disagreement | Disagreement is signal — name it |

## Critical Rules

- **Synthesis takes an evidence-bounded position.** A justified uncertainty, no-change decision or research gap is a legitimate position; do not invent certainty.
- **Every factual claim cites which source.** Inline links are a useful default; preserve the user or destination's required citation format.
- **Disagreement is signal.** Don't paper over it.
- **The so-what is mandatory.** State a justified action, implication, no-change decision or next test, not an invented obligation.
- **Matrix is reproducible.** A second analyst can retrace each cell to the same admitted source and understand the comparison method. The publisher's 90% phrasing is a heuristic, not a measured agreement claim or a mandatory numerical gate.

## Citation Discipline

Every factual claim in the final output is one of:

1. **Direct quote** — verbatim from a source, in quotes, with section / page reference.
2. **Paraphrase with cite** — your wording, source named inline, link to the artifact.
3. **Synthesis claim** — your inference across multiple sources, *labeled as such* ("Synthesis: "), and reproducible from the matrix.

No fourth category. If a claim doesn't fit one of the three, it's a guess — cut it or downgrade it to an open question.

See the complete [cite-your-sources](references/cite-your-sources.md) procedure. Use the citation format required by the actual destination.

## Hook & So-What Discipline

A synthesis that opens with "This document covers…" gets skipped. Force these two beats:

- **Hook (first 2 sentences):** the single most consequential finding, stated in the reader's vocabulary, with the magnitude when supported. Do not invent a number; a qualitative finding can be consequential. Not a methodology-first opening.
- **So-what (closing paragraph):** what the reader should *do differently* on Monday because of this synthesis. A justified no-change conclusion or next evidence test is valid; do not force action without evidence.

Draft and review these two beats *separately* from the body — they need different prompting and different review.

## Common Pitfalls

- Synthesizing without naming the sources first.
- Letting Copilot invent agreement that isn't there.
- A decision-support synthesis with no warranted implication or recommendation. A requested literature review can legitimately conclude with a research gap or uncertainty.
- Skipping the matrix — it's the audit trail.
- Hook that opens with methodology instead of finding.

## Anti-Patterns

- Synthesizing without naming the sources first.
- Letting Copilot invent agreement that isn't there. Disagreement is signal.
- A decision-support synthesis with no warranted implication; do not force an action into a requested literature review.
- Treating Copilot's first-pass synthesis as the synthesis.

## Verify Before Sending

- [ ] All admitted sources listed, with independence, access and freshness limits disclosed.
- [ ] Per-source extraction complete.
- [ ] Matrix attached.
- [ ] Every claim cites source(s).
- [ ] Disagreements named, not papered over.
- [ ] Hook leads with the finding and its supported magnitude or qualitative scope.
- [ ] So-what states a justified action, implication, no-change decision or next test, with confidence and boundaries.

## Related

- [document-summarization](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/document-summarization/SKILL.md), [decision-memo](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/decision-memo/SKILL.md)
- [cite-your-sources](references/cite-your-sources.md), [verify-before-send](references/verify-before-send.md)
- [confluence-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/confluence-connector/SKILL.md), [onedrive-connector](https://github.com/andreaswasita/copilot-cowork-dojo/blob/10605ba267c18dfd725a3507f4cf14b607a64e9a/skills/onedrive-connector/SKILL.md)
