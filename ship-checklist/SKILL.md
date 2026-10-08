---
name: ship-checklist
description: Run a pre-ship production checklist for web or API projects covering build, env, security basics, and release readiness. Use when the user asks if something is ready to ship, deploy, go live, or needs a launch review.
---

# Ship checklist

Assess release readiness from the repository and any provided environment or deploy context.

## Check areas

### 1. Build and quality

- [ ] App builds successfully
- [ ] Typecheck / lint clean for touched areas
- [ ] Critical tests pass (or gaps are documented)

### 2. Configuration

- [ ] `.env.example` matches required runtime vars
- [ ] No secrets committed
- [ ] Prod vs local config differences are understood

### 3. Product surfaces

- [ ] Primary user flows work (auth, core CRUD, payments if any)
- [ ] Error states are handled for key paths
- [ ] Empty states are not broken

### 4. Security basics

- [ ] Authz checks on sensitive mutations
- [ ] User input validated at boundaries
- [ ] Dangerous defaults removed (open CORS, debug flags, sample keys)

### 5. Operability

- [ ] Health/readiness or smoke path exists when expected
- [ ] Logging is enough to debug failures without leaking secrets
- [ ] Migrations / data backfill plan exists if schema changed

### 6. Docs and handoff

- [ ] README setup still works
- [ ] Breaking changes noted for consumers
- [ ] Rollback plan is clear

## Output format

```markdown
## Ship verdict
Ready | Ready with conditions | Not ready

## Blocking
- item — evidence — fix

## Conditions to ship
- item

## Nice to have
- item

## Suggested next commands
- exact commands to verify remaining risks
```

## Rules

- Base claims on repo evidence; mark unknowns clearly
- Prefer a short blocking list over a vague essay
- Do not deploy or push unless explicitly asked
