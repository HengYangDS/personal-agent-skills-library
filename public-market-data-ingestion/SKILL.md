---
name: public-market-data-ingestion
description: Use when fetching or validating public market data without provider login.
---

# Public Market Data Ingestion

Public data ingestion must preserve source and failure boundaries.

## Workflow

1. Prefer official or clearly public endpoints and document terms, symbols, date range, as-of time, and HTTP status.
2. Write raw or normalized data plus a metadata manifest.
3. On rate limits or failures, fall back only with explicit `fallback=true` metadata.
4. Do not call fallback sample data real market data.

## Required Metadata

`source`, `url_or_path`, `symbols`, `date_start`, `date_end`, `as_of`, `http_status`, `rows`, `fallback`, `errors`, `license_or_terms_note`.
