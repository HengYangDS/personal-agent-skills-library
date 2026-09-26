---
name: ponytail-review
description: Use when reviewing code only for over-engineering, deletion, YAGNI, needless abstractions, dependency bloat, or explicit ponytail review.
---

# Ponytail Review

Review diffs for unnecessary complexity. Does not apply fixes.

## Format

Use one line per finding:

`file:Lx: <delete|stdlib|native|yagni|shrink>: what. replacement.`

- `delete`: dead code, unused flexibility, or speculative feature. Replacement: nothing.
- `stdlib`: hand-rolled behavior the standard library already provides.
- `native`: dependency or code that the platform already provides.
- `yagni`: abstraction with one implementation, setting with no consumer, or layer with one caller.
- `shrink`: identical behavior in fewer lines.

Keep smoke tests and assertions. A single smoke test or assert-based self-check is not bloat.

## Boundaries

Correctness, security, and performance are out of scope; route them to a normal review pass. End with
`net: -<N> lines possible.` If nothing should be cut, write `Lean already. Ship.` and stop.
