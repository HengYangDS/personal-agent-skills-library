---
name: api-stitcher
description: Use when integrating, wrapping, testing, or reconciling APIs, SDKs, OpenAPI specs, webhooks, auth flows, or request/response contracts.
---

# API Stitcher

Connect APIs through explicit contracts and testable adapters.

## Workflow

1. Identify the source of truth: official docs, OpenAPI schema, SDK types, recorded traffic, or existing adapter.
2. Map auth, pagination, retries, rate limits, idempotency, error shapes, and webhooks.
3. Create a thin adapter with typed inputs and normalized outputs.
4. Add contract tests with fixtures for success, validation errors, auth failures, and retryable failures.
5. Document required env vars and operational limits.

## Rules

- Use current official docs for third-party APIs.
- Do not hide provider errors until they are normalized and logged.
- Keep secrets out of tests and logs.
- Prefer generated or schema-backed clients when reliable.
