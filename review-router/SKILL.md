---
name: review-router
description: Use when choosing review lenses, routing code review work, assigning specialist reviewers, or splitting findings by correctness, security, performance, UX, or simplification.
---

# Review Router

Route review effort to the risks that matter.

## Workflow

1. Identify change type, files touched, blast radius, and critical paths.
2. Choose review lenses: correctness, security, performance, data, UX, docs, migration, simplification.
3. Assign each lens a scope and evidence requirement.
4. Run high-risk lenses first.
5. Merge findings into one prioritized review.

## Rules

- Do not duplicate the same review under different labels.
- Use specialist skills only when their trigger fits.
- Keep findings actionable with file/line references.
- Separate blocking issues from polish.

For an explicit motion review (animation, transition, gesture, drag/swipe, or Motion/Framer Motion), add `review-animations` as a narrow craft lens. Do not use it for static visual, general-code, security, or accessibility reviews; retain the corresponding specialized lens for those concerns.
