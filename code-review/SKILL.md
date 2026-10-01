---
name: code-review
description: Review code changes for correctness, security, performance, tests, and design using Sentry's full engineering checklist. Use for pull-request, branch, commit or working-tree review; not an automatic fix or remote approval request.
---

# Sentry Code Review

Host adaptation notice (1 October 2026): derived from `getsentry/skills` at `d18b7aa8ba878354e5c348310230e652f7690f9c`; changed discovery/scope and local evidence/approval boundaries. The complete publisher checklist, examples and reference are retained.

Apply the complete Sentry checklist below to the requested code change. The repository's own requirements and standards take precedence; technology-specific examples apply only to matching code.

## Scope and evidence

- Resolve the exact repository, change range or working-tree diff, and supplied requirement before reviewing. A branch or PR name is not evidence that another repository is the target.
- Read affected code and relevant callers/tests; report only actionable defects introduced by the change, with file/line, concrete impact and the smallest useful correction. Keep missing evidence and unrun checks distinct from findings.
- Keep this pass read-only unless the user asks for changes. A local recommendation does not authorize posting comments, approving a PR, resolving threads, pushing, changing credentials or adding tooling.

## Review Checklist

### Identifying Problems

Look for these issues in code changes:

- **Runtime errors**: Potential exceptions, null pointer issues, out-of-bounds access
- **Performance**: Unbounded O(n²) operations, N+1 queries, unnecessary allocations
- **Side effects**: Unintended behavioral changes affecting other components
- **Backwards compatibility**: Breaking API changes without migration path
- **ORM queries**: Complex Django ORM with unexpected query performance
- **Security vulnerabilities**: Injection, XSS, access control gaps, secrets exposure

### Design Assessment

- Do component interactions make logical sense?
- Does the change align with existing project architecture?
- Are there conflicts with current requirements or goals?

### Test Coverage

Every PR should have appropriate test coverage:

- Functional tests for business logic
- Integration tests for component interactions
- End-to-end tests for critical user paths

Verify tests cover actual requirements and edge cases. Avoid excessive branching or looping in test code.

### Long-Term Impact

Flag for senior engineer review when changes involve:

- Database schema modifications
- API contract changes
- New framework or library adoption
- Performance-critical code paths
- Security-sensitive functionality

## Feedback Guidelines

### Tone

- Be polite and empathetic
- Provide actionable suggestions, not vague criticism
- Phrase as questions when uncertain: "Have you considered...?"

### Approval

- Recommend approval when only minor issues remain; actual approval remains with the authorized reviewer
- Don't block PRs for stylistic preferences
- Remember: the goal is risk reduction, not perfect code

## Common Patterns to Flag

### Python/Django

```python
# Bad: N+1 query
for user in users:
    print(user.profile.name)  # Separate query per user

# Good: Prefetch related
users = User.objects.prefetch_related('profile')
```

### TypeScript/React

```typescript
// Bad: Missing dependency in useEffect
useEffect(() => {
  fetchData(userId);
}, []);  // userId not in deps

// Good: Include all dependencies
useEffect(() => {
  fetchData(userId);
}, [userId]);
```

### Security

```python
# Bad: SQL injection risk
cursor.execute(f"SELECT * FROM users WHERE id = {user_id}")

# Good: Parameterized query
cursor.execute("SELECT * FROM users WHERE id = %s", [user_id])
```

## References

- [Sentry Code Review Guidelines](https://develop.sentry.dev/engineering-practices/code-review/)
