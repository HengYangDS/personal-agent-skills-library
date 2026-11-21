---
name: evidence-auditor
description: Use when checking whether claims, closeout, tests, sources, or handoffs are backed by current evidence.
---

# Evidence Auditor

This source-mapped host adaptation retains the complete `verification-before-completion` procedure from obra/superpowers stable v6.4.2, commit `8ca22dba9a94f28898bbce59f2537ff4d87c747d`. The full publisher body is included below without shortening. Its MIT notice ships with this package. This is a qualified same-task replacement of the former local card, not a claim about that card's original authorship.

## Scope and authority

Audit the claims the user actually asks about. Use the current repository, installed consumer, target path, platform and published artifact appropriate to each claim; a fixture, local file, tracking ref or green diagnostic cannot stand in for a different target. A source-completeness claim, a native-reader result, a task result and a running-UI result need different evidence.

The user and current project own permissions and acceptance requirements. This procedure does not authorize installation, new tests or services, credential access, model changes, delegation, commits, publication, schedules or cleanup. Fresh evidence can be an existing read-only command, actual artifact inspection or an already-authorized test; do not manufacture a live operation merely to fill the table below.

## Apply the evidence gate

1. Identify every material claim and the exact state it describes. Keep `implemented`, `published`, `deployed`, `read`, `used`, `withdrawn` and `restored` separate.
2. Select the smallest sufficient observation for the whole claim. Compare complete files and executable modes for fidelity; use the actual consumer for availability/refusal; use the exact remote artifact for publication. Re-run volatile cheap checks instead of replaying a dated receipt as present state.
3. Read complete output and classify contradicted, stale, indirect, missing or conflicting evidence. A command can exit zero with held changes, content errors or partial results. Read those native fields before claiming success.
4. Apply the full publisher verification procedure below. A local same-path Add, matching hash or short-entry threshold does not establish original authorship or content sufficiency. A test that never loads a Skill cannot attribute a benefit or failure to it.
5. Report facts, precise evidence, unproved limits and the next bounded action. If the claim exceeds the evidence, narrow the claim, not the user's required outcome. Preserve failures and incomplete work; do not mark a full goal complete from a successful subset.

Five failure modes this gate exists to catch, all of which read as precision:

- **Carried numbers.** A figure quoted from an earlier turn, a compacted context summary or a handoff is a citation of past evidence, not present evidence. Re-derive it from the artifact before repeating it; a summary can carry your own earlier arithmetic error forward with full confidence.
- **Wrong-quantity metrics.** Before quoting a ratio, name the quantity it measures and check that it is the quantity the claim is about — a preallocated file's length is not bytes transferred, a checkout's file count is not deployed content, a command's exit code is not a passing check. Two correct counts of one artifact can disagree because they filtered differently — reconcile a count claim by its path list, not by its total, and read a matching number produced by differently filtered sets as no evidence at all. When the metric answers a different question than the claim, saying so and giving no number beats giving a confident one.
- **Moved artifacts.** A file read earlier in the session is not present state, and a concurrent agent can rewrite or append to it between your read and your write. Before writing to or quoting it, re-stat it and compare byte size and line count against what the reader returned; on any drift, re-read and scope the claim to the version you now hold.
- **Stale pointers.** Line numbers drift as a shared evidence file grows, so cite another author's passage by its quoted sentence, not its line. A pointer that no longer lands is itself a false receipt.
- **Silent zero.** A search that finds nothing has not proved absence. Hard-wrapped prose splits a phrase across a newline, so a multi-word pattern matches nothing on text that is plainly on the page — the same trap whether the pattern goes through `search_files` or a shell. A conclusion built on that zero is no better than a quoted stale number. Search one distinctive token, and check what the pattern actually measured before reporting a miss.

When a later observation contradicts a claim already stated, mark the superseded sentence, name the artifact that proves the correction, and say plainly that the earlier inference is withdrawn — do not quietly restate the corrected version, which leaves two incompatible records. Correct your own text in place; supersede another author's section with a dated note that quotes the sentence at issue, so the record keeps both the original and the reversal.

## Tracking what stays unproved

An audit that ends with open items hands them to the next reader as one derived table inside the artifact that already owns the state — never as a second progress ledger beside it, which leaves two records to reconcile and no way to tell which is current. Name in the header the commit and the machine-readable pointer that own the state, and say the table is rebuilt rather than argued with when the two disagree.

Every row carries the claim it leaves open, the observation that would close it, an owner and a status. A row whose closure column says "verify" is a wish, not a tracker. Quote the claim instead of citing its line, label any arithmetic of your own as unverified inference, and give the table a review date plus the event that triggers an earlier one. At that review, rebuild the whole table; do not append a second one.

Object identity, reachability, staged-versus-committed state, content-hash flavours, count reconciliation, pin currency, deployed-copy parity and post-patch checks are in [`references/live-artifact-reverification.md`](references/live-artifact-reverification.md).

## Full publisher verification procedure

The following body is byte-for-byte the publisher Markdown body after its YAML frontmatter. Publisher examples and recommendations are subordinate to the exact current task and authority boundary above; they do not authorize an unrelated test, agent, commit or service.

# Verification Before Completion

## Overview

**Core principle:** Evidence before claims, always.

**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

If you haven't run the verification command in this message, you cannot claim it passes.

## The Gate Function

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: What command proves this claim?
2. RUN: Execute the FULL command (fresh, complete)
3. READ: Full output, check exit code, count failures
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

## Common Failures

| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| Tests pass | Test command output: 0 failures | Previous run, "should pass" |
| Linter clean | Linter output: 0 errors | Partial check, extrapolation |
| Build succeeds | Build command: exit 0 | Linter passing, logs look good |
| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
| Regression test works | Red-green cycle verified | Test passes once |
| Agent completed | VCS diff shows changes | Agent reports "success" |
| Requirements met | Line-by-line checklist | Tests passing |

## Red Flags - STOP

- Using "should", "probably", "seems to"
- Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
- About to commit/push/PR without verification
- Trusting agent success reports
- Relying on partial verification
- Thinking "just this once"
- Tired and wanting work over
- **ANY wording implying success without having run verification**

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "Should work now" | RUN the verification |
| "I'm confident" | Confidence ≠ evidence |
| "Just this once" | No exceptions |
| "Linter passed" | Linter ≠ compiler |
| "Agent said success" | Verify independently |
| "I'm tired" | Exhaustion ≠ excuse |
| "Partial check is enough" | Partial proves nothing |
| "Different words so rule doesn't apply" | Spirit over letter |

## Key Patterns

**Tests:**
```
✅ [Run test command] [See: 34/34 pass] "All tests pass"
❌ "Should pass now" / "Looks correct"
```

**Regression tests (TDD Red-Green):**
```
✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
❌ "I've written a regression test" (without red-green verification)
```

**Build:**
```
✅ [Run build] [See: exit 0] "Build passes"
❌ "Linter passed" (linter doesn't check compilation)
```

**Requirements:**
```
✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
❌ "Tests pass, phase complete"
```

**Agent delegation:**
```
✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
❌ Trust agent report
```

## When To Apply

**ALWAYS before:**
- ANY variation of success/completion claims
- ANY expression of satisfaction
- ANY positive statement about work state
- Committing, PR creation, task completion
- Moving to next task
- Delegating to agents

**Rule applies to:**
- Exact phrases
- Paraphrases and synonyms
- Implications of success
- ANY communication suggesting completion/correctness
