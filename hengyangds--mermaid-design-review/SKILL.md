---
name: mermaid-design-review
description: Use when authoring, converting, or reviewing a Mermaid diagram whose rendered semantic fidelity and visual quality matter.
---

# Mermaid Design Review

Keep the editable `.mmd` as the semantic source and inspect the actual render before approval. Archify or a hand-authored visual can be a separate presentation artifact, never an assumed Mermaid-equivalent replacement.

## Source and intent

- Identify the reader, intended claim, diagram type, and display context. For a diagram of existing software, inspect the relevant code or authoritative specification; mark proposed architecture as proposed.
- Before drawing, list the essential nodes, directed relationships, condition labels, ordering, and boundaries. For an existing `.mmd`, preserve its topology and labels unless the user explicitly requests a semantic revision. Record each meaningful relationship as an explicit `(from, to, label)` tuple or ordered message; count and recheck the source facts before reporting, rather than relying on a remembered summary.
- For sequence diagrams, before inspecting the PNG, enumerate every source message with its line number and ordinal, including dashed returns; derive the source message count from that ledger, not from visible image elements. Compare each listed arrow and label to the image and cite the source line for any clipped or missing message.
- Choose the smallest Mermaid grammar that represents the intended meaning. Prefer clear, accurate labels over visual ornament or arbitrary brand styling.

## Render, judge, revise

1. Save the `.mmd` and render it with an already installed `mmdc` to SVG and a reviewable PNG. Do not run `npx`, install a renderer, or send private source to a remote renderer as a fallback. If Puppeteer cannot find its bundled browser, verify one existing browser executable and use a temporary `-p` config; do not change global browser configuration. A subsequent sandbox or OS permission denial is a different failure: stop browser retries under that execution boundary, do not weaken the sandbox, and report the unrendered state.
2. Open the first rendered PNG with an image-capable viewer **before** changing layout, spacing, font size, theme, or CSS again. Pixel dimensions, SVG text, and CLI exit codes are not perceptual inspection. Check every arrow direction and relationship label against the semantic list; for sequences check message order, and for states check transitions and terminal conditions. If image inspection is unavailable, stop visual refinement and report that limit.
3. At the intended display size, judge legibility, hierarchy, edge crossings, label collisions, clipping, contrast, and wasted space. Name the observed defect, then make one focused `.mmd` change, rerender, and inspect again; each edit creates a new candidate. Never remove a meaningful edge or condition merely to improve layout, or force SVG width/height to disguise an unsuitable aspect ratio. If two consecutive inspected revisions do not improve the defect, report that limit and offer a separately labeled presentation view.

## Delivery

Return the `.mmd` plus the inspected SVG/PNG, renderer version and command, a semantic-fidelity verdict, a separate visual verdict, and unresolved limits. The final source bytes must match the last rendered-and-inspected candidate; after any later edit, rerender and inspect before delivery. `信` preserves facts, relationships, qualifications, and limits; `达` communicates them clearly and fluently; `雅` requires a distinct judgment of composition, proportion, typography, rhythm, style, and fit to the reader and context. A faithful, readable diagram can still be aesthetically poor. Restraint and visual hierarchy are techniques, not the definition of `雅`. Do not claim visual approval if no image-capable review occurred.
