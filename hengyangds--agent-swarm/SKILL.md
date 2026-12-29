---
name: agent-swarm
description: Use when a task can be split into independent, bounded, read-only subagent work items that can run in parallel — for example two or more unrelated inspections, audits or classifications that do not share mutable state. For each item state its inputs, limits, output, stop condition and merge boundary; keep stateful or mutating work in the primary task.
---

# Agent Swarm

Split only independent tasks; state inputs, limits, outputs, stop condition, and merge boundary.

## Admission

Delegate only when all of these are true:

- the task is bounded and independent;
- its inputs are immutable or read-only;
- failure cannot leave repository, release, service, or host state half-mutated;
- the primary task can keep advancing without waiting for it;
- its result can be reconstructed from tracked state or an explicit receipt.

Keep stateful lifecycle transitions, release publication, service mutation,
Lease/ref/worktree mutation, and long full-proof commands in the primary task.
Subagents may inspect or classify those surfaces, but must not own their
critical mutation path.

Prefer short, receipt-producing audits. A subagent must not own a long-running
shell session, repeatedly poll a process, or carry the only copy of an exact
command/result in its final response. If the work cannot finish in one bounded
inspection, keep it in the primary task or split it at a durable Git/receipt
boundary.

## Failure containment

Treat a generic upstream `The requested operation is unsupported` from a
subagent as an execution-provider failure, not as a repository failure.

1. Do not retry the same agent turn or operation.
2. Do not wait for that agent to recover.
3. Reconstruct the last proven state from Git, receipts, and process state.
4. Continue the deliverable in the primary task through a declared local tool.
5. Report the provider defect separately only if it remains actionable.

Do not respawn an equivalent agent after quota, unsupported-operation, timeout,
or finalization failure. Reuse its durable output and collapse the task back
into the primary critical path.

Avoid long-lived idle agents. When an audit has produced its bounded result,
close or interrupt it rather than retaining it as speculative capacity.
