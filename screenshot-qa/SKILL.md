---
name: screenshot-qa
description: Use when reviewing screenshots for visual regressions, layout fit, clipping, overlap, responsive issues, or UI acceptance evidence.
---

# Screenshot QA

Review screenshots as evidence, not decoration.

## Workflow

1. Identify expected state, viewport, platform, and interaction state.
2. Inspect text fit, overlap, clipping, contrast, scroll position, loading states, and primary task affordances.
3. Compare against design, prior screenshot, or acceptance criteria when available.
4. Record concrete findings with coordinates or visible anchors.
5. Request or capture additional screenshots only for missing states.

## Rules

- Do not infer hidden behavior from a static image.
- Call out uncertainty when the screenshot lacks context.
- Prefer specific UI element references over vague visual critique.
- Pair visual findings with a reproduction path when possible.
