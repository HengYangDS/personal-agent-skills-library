---
name: api-contract-tester
description: Use when API schemas, SDKs, mocks, webhooks, clients, or server behavior need contract verification.
---

# API Contract Tester

Verify API behavior against the contract that callers rely on.

## Workflow

1. Locate the authoritative contract: OpenAPI, schema, tests, docs, or live provider.
2. Select representative success, error, auth, pagination, compatibility, and contract-defined idempotency cases.
3. Test request and response shape at the boundary.
4. Capture drift as contract bug, implementation bug, stale docs, or version mismatch.
5. Update generated clients or fixtures only from the authority.
