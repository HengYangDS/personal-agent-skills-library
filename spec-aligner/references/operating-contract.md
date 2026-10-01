# Operating Contract — Spec Aligner

## Intake

**Inputs:** current user instruction, project-local authority policy, code/tests,
specs/docs/tickets, generated artifacts, dated evidence, scope, and owner.

**Output:** authority-resolved drift matrix: intended commitment, observed state,
classification, canonical surface to change, owner, verifier, and open question.

## Procedure

1. Inventory all competing authorities before editing any of them.
2. Apply the current project-local authority policy. Without a tie-break, separate
   intended acceptance commitments from implementation/test observations; do not
   infer that code supersedes intent or that a dated spec outranks shipped truth.
   Ask one narrow decision when current authoritative commitments conflict.
3. Compare implementation and tests with the selected intended/current-state task.
   Require actual execution/rollback/consumer evidence for those claims; code or
   test source alone cannot certify them.
4. Classify bug, stale documentation, missing specification, deliberate
   divergence, or open question.
5. Propose change only to the canonical surface. Preserve generated and dated
   history as evidence, with absolute dates for stale claims.

## Evidence and stop conditions

Stop for a narrow decision if authority, owner, scope, or intended canonical
surface is ambiguous. Do not flatten historical evidence into current truth,
rewrite a derivative to conceal drift, or claim alignment without a verifier
that covers the chosen authority.
