---
name: api-contract-tester
description: Use when API schemas, SDKs, mocks, webhooks, clients or server behavior need contract verification, or an externally consumed interface changes. Not for unrelated UI work or live-effect authorization.
---

# API Contract Tester

Host adaptation (1 October 2026): retains the complete `api-contract-guard` procedure, both decision/compatibility references and all four examples from `soumyaRauth/skills-hub`, immutable commit `04afa1acf361dd21e8480d1e75e345d2b84120f1`, with its MIT notice. The existing verification role, native task owners and effect boundaries are integrated below; this is a forward source replacement, not proof of the old card's historical ancestry.

> **What does this interface promise — and which of those promises can never be
> taken back?**

Code is cheap to change, and a promise to someone who deploys on their own
schedule is not. Once a mobile build ships, a partner integrates, or a webhook
receiver is written against a payload, every field name, status code and retry
behavior carries weight. *We'll fix it in v2* means running v1 for years.

Coding agents produce endpoints well. What they miss is that this endpoint is
the first in the API to use offset pagination where the others use cursors, or
that `POST /refunds` without an idempotency key will refund twice on the
client's first retry.

The deliverable is a short block of decisions, written before the code:

```
CONTRACT  GET /v1/invoices — public, API-key clients
FOLLOWS   error envelope {error:{code,message}} (src/api/errors.js:3) · cursor
          pagination ?cursor=&limit=, max 100 (GET /v1/payments) · amounts as
          integer minor units + currency · timestamps ISO-8601 UTC
DECIDES   order by (created_at, id) so cursors stay stable under inserts ·
          status is an open enum, clients must tolerate new values · another
          customer's invoice returns 404, identical to a missing one
CHANGE    additive
TEST OWNER → test-pilot: contract tests for page stability and cross-customer 404
```

## Activation

**Engage when** a change adds or alters an interface that someone else deploys
against: a public or partner HTTP or GraphQL API, a webhook sent or received, an
event or message another service consumes, a published SDK or library API, CLI
output or exit codes that scripts parse, a file format others import. Also
engage on changes to the response shape, status codes, errors, pagination,
authentication or versioning of such an interface.

**Stay quiet on unsolicited contract-design work when** every consumer ships in the same deploy, such as an
internal endpoint only this repository's own frontend calls, unless old clients
outlive a deploy (cached single-page apps, installed mobile builds). Also stay
quiet for internal functions and modules, whose callers are the repository caller-discovery owner's
concern, for UI-only work, and for refactors behind an unchanged interface.

An explicit schema, mock, SDK or boundary-verification request engages this Skill even for a same-deploy interface. Use the declared contract and existing test owner; do not invent a public-consumer promise or require a migration merely because the test is local.

**Depth** `CONSULT`: the decisions block, then the work. `ACTIVE` when designing
a new public API or making a breaking change. Never `GATING`.

## Host integration and effects

Use `api-stitcher` for the integration adapter, `repo-cartographer` only when caller discovery is needed, `test-pilot` for focused test execution, and the existing requested security/review lens for authorization enforcement. These are available task owners, not a requirement to install the publisher ecosystem or delegate automatically. When a needed specialist is absent, perform the bounded check inline and disclose its limits.

Loading this file does not engage it on later unrelated requests. Keep decisions in the existing schema, issue, test or approved project owner; create no `.proofbuild`, `.project-compass`, ecosystem state or lessons file. Reading this procedure does not authorize memory writes, an endpoint change, dependency installation or publication.

Resolve the authoritative intended contract and the exact observed producer/client separately. A coherent implementation, live response or generated client does not authorize silently amending a promised contract. Use immutable source/fixtures and the established local tests first. Before any authenticated or effectful call, bind the exact consumer, identity, endpoint, method, payload, permission, cleanup and caller-owned deadline. Do not log secrets or retry an unchanged authentication denial. A test or resolver preview can have effects; inspect the actual command, not its label.

## Non-negotiable rules

1. **Conventions are read, not assumed.** Before recommending a shape, find how
   this API already does it: an existing endpoint, the error helper, the OpenAPI
   or GraphQL schema, the SDK. Cite the location. A recommendation that ignores
   the house convention is a new inconsistency, however good it is in the
   abstract.
2. **Deviations are explicit.** When the new surface must differ, write it as a
   `NEW DECISION` with its reason. Never introduce a second style quietly.
3. **Consumers are evidenced.** Claim an external consumer only from evidence:
   a mobile app in the repository, a published OpenAPI document, versioned
   routes, API keys, webhook subscriptions, documentation addressed to
   integrators, a package published to a registry. Otherwise it is an open
   question.
4. **Every change is classified.** `ADDITIVE`: a new optional field, a new
   endpoint. `BEHAVIORAL`: the same shape with a different meaning, which is the
   dangerous one. `BREAKING`: a field removed, renamed or retyped; a newly
   required input; tighter validation; a changed status code, ordering or
   pagination; a changed auth scope. A behavioral change is breaking for every
   consumer that relied on the old meaning.
5. **Irreversible decisions are written down**, in the decisions block and, when
   the project keeps one, in the schema or API documentation in the same change.
6. **No best-practice lecture.** Every line in the block is a convention followed
   (with its location), a decision made (with its reason), or a question for a
   person. Anything else is deleted.
7. **Short.** The block fits in about ten lines. Detail is available when asked
   for.

## Workflow

### 1. The surface and its consumers

Name the kind of interface: HTTP, GraphQL, webhook, event, SDK, CLI or file. Name
its visibility: public, partner, internal but separately deployed, or internal
and same-deploy. Then state the consumer evidence. For same-deploy only, skip unsolicited public-contract design, but continue an explicitly requested boundary-verification task. If caller discovery is needed, use the existing repository owner.

### 2. Harvest the conventions

Find two or three existing interfaces of the same kind, and read off:

- naming and casing, and ID format
- the error envelope and code vocabulary
- pagination style, parameter names and maximum page size
- filtering and sorting syntax
- authentication and scopes
- idempotency header
- versioning scheme
- timestamps and time zones, money representation
- null versus absent, envelopes versus bare arrays
- rate-limit headers
- webhook signing and retry schedule

Each becomes a `FOLLOWS` line with its location. If nothing comparable exists,
say so: this surface sets the convention, and that is itself a decision.

### 3. Decide what cannot be taken back

`references/contract-decisions.md` lists the decisions per interface kind, and
what goes wrong later when each is left implicit. The ones that come up most:

- **Any interface:** identifiers, field names, types, nullability, whether an
  enum is open, machine-readable error codes, default ordering.
- **Writes:** idempotency and retry safety, concurrency control, partial
  success in batch operations.
- **Lists:** page stability under inserts, maximum page size, and whether to
  return totals, which are expensive to compute and impossible to withdraw.
- **Webhooks and events:** at-least-once delivery and the event id receivers
  deduplicate on, ordering, signing with a timestamp and replay window, the
  retry schedule, payload versioning.

### 4. Classify a change to an existing contract

Go field by field: `ADDITIVE`, `BEHAVIORAL` or `BREAKING`. A breaking change
needs a stated migration path, and `references/compatibility.md` has the usual
ones: add alongside and deprecate, a new version, dual-emit for events, a sunset
date. Also say how consumers find out.

### 5. Write it down, then hand off

Put the decisions block before the work. Update the contract document the
repository keeps in the same authorized change. Use its existing tests and `test-pilot` as appropriate: the shape, error codes, page stability, contract-promised idempotent retry, and signature verification. Do not generate a new client or fixture from observed drift until the contract owner resolves it.

## Turn decisions into executed contract tests

1. Pin the intended schema/docs, source or SDK revision, actual consumer version and the exact local boundary. Mark an observed field/default as observed when no normative source exists; do not silently turn a sample into a promise.
2. Select success, validation/error, auth/tenant isolation, null/absent, pagination, units, enum openness, rate-limit, retry, webhook and compatibility cases that this contract actually defines. Record unsupported or unknown cases explicitly. A write with no documented idempotency must not be replayed to "test" a guarantee the provider never gave.
3. Use the repository's schema/client and fixture/test runner when available. A thin typed adapter normalizes only declared behavior, preserves useful provider error details and ignores additive fields only when the contract permits it; do not invent a framework or hide malformed output. Generated clients follow the resolved authoritative contract.
4. For each changed promise, pair the old client with the candidate producer and exercise migration stages as well as the final shape. Closed-enum additions, narrower validation, units/meaning changes, ordering and auth-scope changes can break a caller even when a structural diff looks additive.
5. Run the exact admitted cases and retain command, input/source hashes, version, actual result, cleanup and untested branches. Classify failures as contract inconsistency, producer/client defect, stale docs/fixture or version mismatch. A proposed test, successful parser or catalog list is not a passed provider contract.
6. Return the contract/change block where useful, the concrete tests executed, their observable results and remaining gaps. Leave live production calls, broader client rollout and unresolved intended-contract amendments held at their actual owner.

## What this skill is not

- **Not an API style guide.** The house style is whatever this repository
  already does. The skill enforces consistency with it, not a preference.
- **Not a security review.** Authorization depth, rate limiting and data
  exposure belong to the selected security owner. This skill states which principal the
  contract lets see what, and hands the rest over.
- **Not an impact map.** It decides what an interface should promise. Impact
  Map finds who, in this repository, already depends on what it promises now.

## References

- `references/contract-decisions.md` — the decisions per interface kind, and what goes wrong later without them
- `references/compatibility.md` — additive, behavioral and breaking changes, and migration paths

## Worked examples

`examples/public-list-endpoint.md` — a public list API that follows the house
conventions · `examples/outgoing-webhook.md` — a webhook's delivery contract ·
`examples/breaking-rename.md` — a field rename that a separate service consumes ·
`examples/internal-endpoint.md` — the endpoint that gets no contract block.
