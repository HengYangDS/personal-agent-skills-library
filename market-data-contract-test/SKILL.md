---
name: market-data-contract-test
description: Use when validating CSV, Parquet, or OHLCV market-data files against requested symbols, trading sessions, timezone, adjustment basis, and a source manifest before research or backtests.
---

# Market Data Contract Test

Check the delivered bytes, not the filename or intended pipeline. A readable file can still have incomplete or misattributed market coverage.

## Required inputs

Identify the exact data file, source manifest, requested symbol universe, date interval, exchange calendar, timezone, and raw or adjusted price basis. If an expectation is missing, mark that check unverified; do not invent a trading calendar or silently substitute sample data.

## Checks

1. Verify required columns and types; parse dates and numbers; reject duplicate `(symbol, session)` keys, null or nonfinite required values, and unsorted sessions.
2. Normalize timestamps to the declared exchange timezone, including daylight-saving boundaries. Build the expected symbol-session grid from the requested interval and calendar; report exact missing and unexpected pairs. Min/max dates alone do not prove coverage.
3. Check OHLC invariants (`high >= max(open, close)`, `low <= min(open, close)`, nonnegative prices and volume) where those fields exist. Distinguish raw from adjusted prices; do not validate a split-adjusted claim using only raw `close`.
4. Reconcile actual symbols, sessions, row counts, source, fallback flag, as-of time, adjustment basis, and file hash with the manifest or run receipt. A script reference is not evidence that it produced these bytes.
5. Fail closed on a material gap, extra symbol, duplicate, source mismatch, adjustment conflict, or undisclosed fallback. If the calendar, adjustment history, or manifest is unavailable, return `needs_evidence` rather than `pass`.

## Result

Report `pass`, `fail`, or `needs_evidence`; the exact checked files and hashes; each material finding with symbol/session or row coordinates; and the remaining source or calendar limits. Contract validity alone does not admit an investment or live-trading claim.
