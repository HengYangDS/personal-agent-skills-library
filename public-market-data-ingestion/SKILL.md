---
name: public-market-data-ingestion
description: Use when fetching or validating public market data without provider login.
---

# Public Market Data Ingestion

Fetch or validate public financial data while retaining the exact source, time and failure boundary. The complete MIT [AkShare procedure](references/akshare/akshare.md), both full API references, all original helpers/examples and notice are retained from `succ985/openclaw-akshare-skill` at `a3929e1bed1803e867ddde4465513dd44a0d023c`. No stable release was observed. This is a same-task forward adaptation, not the former card's ancestry or an automatic AkShare installation.

## Choose a source for the actual request

1. Establish instruments/universe, venue, interval, timezone/session, date range, adjustment convention, as-of/availability time, intended use and output destination. Preserve the existing repository lock/runtime and chosen provider; do not infer a U.S., A-share or crypto source is interchangeable.
2. Prefer the requested official or clearly public endpoint with applicable terms. Resolve an existing native fetcher/CLI/runtime before adding a dependency. A public HTTPS reader can fetch a source that does not need an SDK; use the complete AkShare route for its supported Chinese/HK/U.S./fund/futures/macro tasks when that library is already available in the authorized project runtime.
3. Read [AkShare API reference](references/akshare/references/akshare_api.md) and [common functions](references/akshare/references/common_functions.md) for the needed operation. Check current official API names and result columns before running; publisher examples and verification reports are historical source, not proof of today's endpoint behavior.

## Fetch and retain raw evidence

Preview the exact source URL/query and output parent/path. Use closed stdin, a caller-owned deadline, bounded size/pagination and exact owned-process cleanup. Stop unchanged authentication, permission and rate-limit failures; do not create credentials or silently widen the requested source scope.

For a reviewed no-login HTTPS CSV endpoint, the native command shape is:

```bash
curl --fail --silent --show-error --location --max-time <seconds> \
  --output <owned-raw.csv> --write-out '%{http_code}\n' '<reviewed-public-url>'
```

Resolve the actual executable and replace placeholders from the confirmed task. An outer deadline still owns descendant cleanup. Record actual HTTP status/error and requested/effective public URL without credential-bearing query values. If an SDK does not expose HTTP status, record it as unknown; do not fabricate `200` from a nonempty DataFrame.

Preserve raw response bytes with source/query/retrieval time before normalization. A failed partial file is failed evidence, not a dataset. HTML, an error body, an empty table or a captcha is not usable market data merely because transport exited zero.

## Validate without silently repairing the data

- Verify schema and observed row count; requested and returned symbols/date coverage must agree. Preserve leading zeros and venue qualifiers in instrument identifiers.
- Check timestamp parsing, ordering, duplicates, session/timezone and missing intervals against the instrument's actual calendar. Do not invent trading rows or fill gaps with generated prices.
- Verify numeric types, finite values, nonnegative volume and applicable OHLC relationships. Separate rejection, documented source gaps and authorized normalization; keep the raw preimage.
- Record currency, volume units, adjustment basis and raw versus adjusted values. Latest adjusted history does not establish a point-in-time research view; macro revisions and index-universe changes need availability/vintage evidence.
- Compare normalized output to raw inputs, transformation code/revision and exact output hashes. A file path in a script is not proof that it produced the delivered bytes.

## Original AkShare helper boundary

The full [CLI helper](references/akshare/scripts/akshare_tool.py) remains unchanged. It has automatic three-attempt retries, a home cache that can remove expired files, output truncation in table display and provider-specific assumptions. Do not run its installers, cache-clearing command or network test scripts implicitly. Prefer the existing runtime's direct supported API with a bounded native caller for this task; use its CLI only after qualifying the actual retry/cache/output effects.

The helper does not attach source/HTTP/availability/fallback lineage to every result. Successful export or its historical `VERIFICATION_REPORT.md` is not data-quality or current-provider acceptance. Native `--no-cache` changes cache use, not retry count or credential policy. Preserve project constraints and report a missing runtime instead of running `pip install` or a publisher installer automatically.

## Fallback and failure

Use another provider only when the source switch is permitted and the changed market coverage/terms/definitions are understood. Set `fallback=true`, retain the primary failure and label the replacement source. Synthetic/sample/manual/cached data must retain its own class and as-of boundary; it is never silently relabeled as freshly fetched real data. If no valid permitted source works, return a data gap, not invented rows or repeated unchanged calls.

## Required handoff

Keep an existing project data/evidence owner or an adjacent manifest containing `source`, `url_or_path`, `symbols`, `date_start`, `date_end`, `as_of`, `http_status`, `rows`, `fallback`, `errors`, `license_or_terms_note`, plus retrieval time, raw/output identities and relevant interval/timezone/adjustment metadata. Unknown fields remain explicit.

Report delivered paths, verified coverage, source class, actual checks and limitations. Read changed outputs back and clean only exact disposable partial/task files after qualification. Data ingestion alone does not admit a strategy, investment claim or live-trading pilot.
