# Operating Contract — Ponytail Review

## Intake

**Inputs:** declared diff/base revision, deletion/YAGNI review question, project
instructions, and any evidence of actual use or non-use.

**Output:** only permitted one-line findings plus exactly one terminal result:
`net: -<N> lines possible.` or `Lean already. Ship.`

## Procedure

1. Verify the request is narrow complexity review, not correctness, security,
   performance, or implementation work.
2. Trace claimed redundancy to a caller, configuration consumer, dependency, or
   platform capability. Do not infer deadness from appearance alone.
3. Emit a finding only in the `SKILL.md` taxonomy and exact line format.
4. Retain smoke tests and assertions unless independent evidence shows they are
   obsolete.
5. State the net deletion conclusion once; do not apply edits or broaden scope.

## Evidence and stop conditions

Stop and route to a normal review when correctness/security/performance enters
the question; when the diff/base is unavailable; or when generated/vendor code
makes ownership unclear. A potential deletion is not authority to delete.
Record the precise path/line and evidence used; do not manufacture usage facts.
