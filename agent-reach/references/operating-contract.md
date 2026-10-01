# Operating Contract — Agent Reach

## Task contract

**Objective:** Answer an internet-research question through the selected
read-only platform route, preserving source provenance and backend state.

**Inputs:** research question, platforms or URLs, recency window, expected
depth, and any user-provided scope or jurisdiction limits.

**Procedure:**

1. Choose the route table category and announce the platform/backend.
2. Run `agent-reach doctor --json` before a multi-backend or login-dependent
   route; record the selected `active_backend` or its absence.
3. Collect only the minimum results needed, then open or extract the primary
   material before making material claims.
4. Reconcile agreement and conflict across sources; distinguish source facts,
   inference, and unavailable evidence.
5. Return the answer with source URL, observed time, platform/backend, concise
   supporting excerpt or field, and uncertainty/coverage limits.

## Verification and evidence

The evidence ledger must identify: query or URL, command/adapter, timestamp,
source URL or item identifier, backend selected, relevant result, and any
failed fallback. `doctor --json` proves local route selection only; it does not
prove source truth. A search-result snippet does not prove a claim without the
underlying item.

## Failure routing

| Condition | Required response |
|---|---|
| Adapter missing, unauthenticated, rate-limited, or blocked | Preserve the error; use the documented read-only fallback in the category reference, or report a hold. |
| A reference instructs installation, login, cookie import, configuration, update, or restart | Do not perform it. State the prerequisite and route it to the owning approved workflow. |
| Content requires a post, message, reaction, follow, or other write | Stop; this package has no authority for external writes. |
| Sources conflict or are stale | Report the conflict and dates; do not force a single conclusion. |

## Native diagnostic side effects

Use `agent-reach doctor --json`, never bare `doctor`, for a route check. The installed 1.5.0 JSON branch returns before `_install_skill`; its text branch installs raw packages into existing Claude/shared Skill roots and replaces links. Original native dispatch reproduced both effects in an owned offline HOME with route checks stubbed. That is dispatch/installation evidence, not live platform health. Do not invoke setup, install, Skill registration or uninstall as diagnostic recovery; package projection belongs to the current central Manager.

## Authority boundary

This package is an evidence-gathering route, not authority to alter hosts,
tools, identities, credentials, platforms, or skill lifecycle. It may describe
the official update/configuration path but must not execute it.
