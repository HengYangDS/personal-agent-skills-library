---
name: screenshot-qa
description: Use when reviewing screenshots for visual regressions, layout fit, clipping, overlap, responsive issues, or UI acceptance evidence.
---

# Screenshot QA

Review supplied images as evidence, without inferring hidden behavior. For paired design/before/after comparison, this package preserves the complete `TerminalSkills/skills` `image-compare` v2.0.0 at commit `2b499e1159ed201c7f2a40a52556c483c9786ca2`: [the full original procedure](references/image-compare/image-compare.md), metadata and Apache-2.0 notice. The publisher's complete first Python example is extracted verbatim to `scripts/imgdiff.py`; it is not a homemade comparator or vendor patch. `pyproject.toml` and the native `uv.lock` provide the reviewed Python 3.12 runtime separately from the original. This is a same-task forward extension/adaptation, not historical ancestry proof of the former card.

## Select the evidence mode

- One static image: use the source/intent checks below. Inspect the whole supplied image, then task-relevant regions. Without a baseline, do not report a pixel delta, SSIM, unseen responsive state or working interaction.
- Two aligned images: read [the complete original image-compare procedure](references/image-compare/image-compare.md), including settings, measured-noise controls, examples and every documented limitation. Use the reviewed original helper/runtime; then inspect the actual images and diff, not only percentages.
- Live UI or a code repair: use the current admitted design/browser workflow. This Skill does not authorize foreground capture, browser navigation, install, production write or another service by itself.

## Establish intent and trustworthy inputs

Resolve the exact image paths/source, reference versus candidate, screen/state, viewport, scale, renderer, intended change and acceptance. Preserve raw inputs. If the expected design, image identity or scope is missing, label that gap; do not treat unfamiliar appearance as a defect.

Compare semantic/content fidelity first: required text, labels, counts, visual encoding, controls, grouping and emphasis. Then inspect clipping, overlap, alignment, spacing, typography, hierarchy, imagery and task affordances. A missing button on a long page can be materially important despite a tiny overall pixel percentage.

## Use the original exact dependency owner

Find the current installed `uv` and a permitted Python 3.12 runtime on the destination. Do not change another project's lock or globally install image libraries. The package project is a single native UV environment, not a controller. Before first setup or a version change, inspect this exact lock's registry identities/wheels/advisories through the owning dependency workflow; no build backend or script is implicitly permitted.

After that runtime is qualified, the native invocation is:

```bash
UV_PROJECT_ENVIRONMENT="${XDG_DATA_HOME:-$HOME/.local/share}/skill-runtimes/screenshot-qa" \
uv run --project <resolved-skill-directory> --frozen --no-dev --no-build \
  --no-python-downloads --python <existing-python-3.12> \
  <resolved-skill-directory>/scripts/imgdiff.py <reference.png> <candidate.png> \
  --out <owned-output-directory>/diff.png
```

Replace placeholders with the current exact source, inputs and owned output; do not run them literally. Keep interpreter identity, lock and native runtime installation owner explicit. Recovery uses the same complete original script and frozen lock with wheel-only native UV, not copied virtualenv binaries, modified system Python or credentials.

## Qualify the original comparator

The original script and examples stay unchanged; the following limits govern its use:

- Confirm same screen extent/aspect ratio, scale, orientation and desired alignment before `pad` or `resize`. A small ratio difference below its 0.01 test can still distort comparison. Do not normalize away missing required content.
- Tolerance, masks and changed-percentage budgets are caller choices tied to measured unchanged controls and the actual requirement, not automatic approval. Reject invalid tolerance, negative/out-of-bounds masks or an unspecified budget before invocation; the original helper does not validate all those inputs.
- `identical` is evaluated after ignore masks; it is not whole-original-image identity. `regions` contains at most twenty boxes, even if `regions_total` is larger. State omissions and inspect relevant crops rather than claim every difference was reviewed.
- The helper's size-padding force marks the uncovered strip changed even where an ignore rectangle overlaps it. Record that original behavior instead of interpreting it as a new visual defect or modifying the vendor algorithm.
- SSIM measures image similarity, not semantic correctness, usability, brand fit or accessibility. A single screenshot cannot attest keyboard access, focus behavior, ARIA, performance, data freshness or hidden states.
- Color-profile, anti-aliasing, JPEG/resampling and font differences must be separated from design changes. Preserve the raw files and settings; no silent color conversion or new tolerance merely to pass.

## Inspect and report

Read the complete source procedure, execute only admitted local inputs/outputs, then view the reference, candidate, diff and relevant crops. Give settings, dimensions/scale, changed pixels/regions and exact coordinates with a stated cut-off. Classify each significant change as intended, regression, rendering noise or unknown, using the supplied design/acceptance.

For a single-image review, give specific visible anchors and consequences without made-up metrics. If contrast is material, measure actual colors/weight/context using the current accessibility criterion; appearance or a 44px heuristic alone is not WCAG AA acceptance. Do not infer invisible behavior or author identity.

A repair request changes only the exact task-owned source and requires fresh rendering and relevant behavior checks. Preserve private inputs, native settings/models and complete evidence. No upload to GitHub, cloud image service, automatic PR rewrite, user-session capture or recurring screenshot job follows from this Skill.
