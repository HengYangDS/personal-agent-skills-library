---
name: local-mem0-memory
description: Use when a user asks to remember, correct, or forget a durable fact or preference in local Mem0, or when a task needs a previously curated source-linked fact rather than raw conversation search.
---

# Local Mem0 Memory

Mem0 is the correctable, curated memory layer on this workstation. It is not a transcript archive, current-state authority, task ledger, or substitute for repository instructions.

## Route by need

- For the original wording of a past conversation, read the harness's own transcripts: Claude Code's native session search, or `rg -z` over both `~/.codex/sessions` and `~/.codex/archived_sessions`.
- For an existing repository's synthesized knowledge pages, use Hindsight when relevant.
- For deliberately retained decisions, preferences, procedures, and facts that need exact correction or deletion, use the local `agent-memory` MCP tools.
- For current Git, issue, database, policy, model, or deployment state, read the current owner instead of treating any memory result as proof.

## Read and write

Pass the absolute active workspace to `memory_recall`. Select `project` (default) or `personal` deliberately; project memory follows the Git common directory across linked worktrees unless an explicit configured project key is selected. Non-Git roots require an explicit binding. A binding is a namespace, not an access grant; never infer shared ownership from a name, remote URL, or local UID. A result must include its source reference and observation time. Reopen the source and revalidate before making a present-tense claim or effectful change.

Write only a compact fact the user explicitly asked to retain or a durable decision already accepted in its authoritative source. Supply a specific `source_ref` and one class: `decision`, `preference`, `procedure`, or `fact`. Use `memory_remember` for exact approved wording. Use `memory_distill` only for a bounded, reviewed input when local inference adds value; it is not an automatic raw-transcript importer and retries may change extraction. Do not submit credentials, private keys, full transcripts, or unreviewed third-party text. An expiration date is appropriate for time-limited claims.

For an existing visible exact memory, repeating the same source, class, text, and expiration returns `UNCHANGED`. Changing `expires_on` preserves the ID and returns `UPDATE`; omitting or passing null clears its expiration. Do not replay inferred `memory_distill` as though it had exact-write idempotency.

Use `memory_correct` for a known memory ID and pass the `revision` from its latest recall/list as `expected_revision` to refuse stale corrections. Reload rather than forcing a conflicting update. Use `memory_forget` for one ID, and `memory_revoke_source` when that source must no longer be recalled; pass the latest resolved `scope_id` as `expected_scope_id` to refuse namespace rebinding before deletion. Source revocation blocks later Mem0 re-ingestion and ID-based history, even if physical deletion is interrupted; retry only the exact source revocation to finish cleanup. It does not by itself remove copies in native agent sessions and their transcripts, including the retired Episodic Memory's cold export, or in Hindsight; audit those owners separately when deletion scope requires it. Exact source strings are not content-wide erasure. Do not call broad reset or infer deletion permission from a search result.

## Failure boundary

`memory_doctor` reports configuration, not an end-to-end health verdict. If a call fails, inspect the exact tool error and local service status once; do not switch to a cloud Mem0 endpoint, enable hidden provider fallback, or retry effectful writes blindly. The local runbook is at `docs/runbook.md` in the `agent-memory` source repository.
