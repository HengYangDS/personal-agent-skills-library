---
name: review-router
description: Use when choosing review lenses, routing code review work, assigning specialist reviewers, or splitting findings by correctness, security, performance, UX, or simplification.
---

# Review Router

Use the complete Anthropic PR Review Toolkit procedure below to select useful review lenses and consolidate actionable findings. The original toolkit and all six complete lens definitions are retained byte-exact under [references/pr-review-toolkit](references/pr-review-toolkit/README.md). This is a role-matched forward replacement of the former short card, not a claim about its historical ancestry.

## Apply the publisher workflow on this consumer

- Bind the review to the user's actual change, base revision, affected behavior and existing repository requirements. An unstaged `git diff` is only the publisher's default; include staged, committed, new or generated changes when they belong to the requested scope. Do not turn missing repository context into approval.
- The original `allowed-tools`, `$ARGUMENTS`, plugin commands and agent frontmatter are reference material, not a grant, a registered command, or a model selection. Use the current consumer's permitted native tools and current configured model. This package does not install the plugin, register agents, invoke another provider or change permissions.
- Read the complete relevant lens definition before using its criteria. Use available authorized specialists when they are appropriate; otherwise perform the same focused read-only pass directly and disclose that it was not an independent reviewer. Do not create subagents merely because an archived example says to. Deduplicate shared evidence instead of repeating the same review under several labels.
- Review behavioral test coverage whenever production behavior changes, even if no test file changed. Project-specific logging APIs, error IDs, Sentry/Statsig integration, React conventions and absolute catch/fallback claims in the original agents apply only when the actual project's contract supports them. An intentional, observable fallback or documented optional behavior is not automatically a defect.
- Preserve the original qualitative criteria, but keep confidence, severity, numeric examples and ratings distinct. Scores are advisory judgments, not calibrated probabilities, an independent completion gate or permission to declare a change safe. Report material uncertain risks as uncertain; a confidence threshold must not hide a high-impact untested boundary.
- A review produces findings, evidence, limits and recommended actions. The original simplifier is advisory here; code edits, test execution, commit/push, publication and reruns have their own task scope. Re-review the changed acceptance boundary after a fix rather than restarting every lens.

## Select a focused complete lens

| Concern | Complete source | Evidence to inspect |
| --- | --- | --- |
| Correctness, repository requirements and real bugs | [code-reviewer](references/pr-review-toolkit/agents/code-reviewer.md) | Exact changed behavior, callers, project rules and a reproducible failure path. |
| Behavioral tests and meaningful negative cases | [pr-test-analyzer](references/pr-review-toolkit/agents/pr-test-analyzer.md) | Test assertions against the changed contract, including critical error and integration paths. |
| Error propagation, hidden failures and fallback | [silent-failure-hunter](references/pr-review-toolkit/agents/silent-failure-hunter.md) | Catch scope, observable outcome, cleanup, actual fallback requirements and diagnostic exposure. |
| Domain invariants and invalid states | [type-design-analyzer](references/pr-review-toolkit/agents/type-design-analyzer.md) | Construction/mutation boundaries, encapsulation and behavior that an invalid state could break. |
| Comments, docs and unsupported claims | [comment-analyzer](references/pr-review-toolkit/agents/comment-analyzer.md) | Each claim against implementation, assumptions, documented limits and the intended reader. |
| Unnecessary complexity after correctness is settled | [code-simplifier](references/pr-review-toolkit/agents/code-simplifier.md) | Behavior-preserving recommendations and the actual project's standards; no automatic rewrite. |

Security, performance, data, accessibility, migration and static UI need their corresponding currently permitted specialist when that risk actually exists; this toolkit does not certify those disciplines. For an explicit motion review (animation, transition, gesture, drag/swipe, or Motion/Framer Motion), use the available `review-animations` Skill as the narrow craft lens. Do not substitute it for static visual, general-code, security or accessibility review.

Return one prioritized review with exact scope, evidence-linked findings, user impact, blocking versus advisory status, unproved boundaries and the next useful action. Absence of findings is not exhaustive proof, and a routing plan is not completed review execution.

## Complete publisher workflow

# Comprehensive PR Review

Run a comprehensive pull request review using multiple specialized agents, each focusing on a different aspect of code quality.

**Review Aspects (optional):** "$ARGUMENTS"

## Review Workflow:

1. **Determine Review Scope**
   - Check git status to identify changed files
   - Parse arguments to see if user requested specific review aspects
   - Default: Run all applicable reviews

2. **Available Review Aspects:**

   - **comments** - Analyze code comment accuracy and maintainability
   - **tests** - Review test coverage quality and completeness
   - **errors** - Check error handling for silent failures
   - **types** - Analyze type design and invariants (if new types added)
   - **code** - General code review for project guidelines
   - **simplify** - Simplify code for clarity and maintainability
   - **all** - Run all applicable reviews (default)

3. **Identify Changed Files**
   - Run `git diff --name-only` to see modified files
   - Check if PR already exists: `gh pr view`
   - Identify file types and what reviews apply

4. **Determine Applicable Reviews**

   Based on changes:
   - **Always applicable**: code-reviewer (general quality)
   - **If test files changed**: pr-test-analyzer
   - **If comments/docs added**: comment-analyzer
   - **If error handling changed**: silent-failure-hunter
   - **If types added/modified**: type-design-analyzer
   - **After passing review**: code-simplifier (polish and refine)

5. **Launch Review Agents**

   **Sequential approach** (one at a time):
   - Easier to understand and act on
   - Each report is complete before next
   - Good for interactive review

   **Parallel approach** (user can request):
   - Launch all agents simultaneously
   - Faster for comprehensive review
   - Results come back together

6. **Aggregate Results**

   After agents complete, summarize:
   - **Critical Issues** (must fix before merge)
   - **Important Issues** (should fix)
   - **Suggestions** (nice to have)
   - **Positive Observations** (what's good)

7. **Provide Action Plan**

   Organize findings:
   ```markdown
   # PR Review Summary

   ## Critical Issues (X found)
   - [agent-name]: Issue description [file:line]

   ## Important Issues (X found)
   - [agent-name]: Issue description [file:line]

   ## Suggestions (X found)
   - [agent-name]: Suggestion [file:line]

   ## Strengths
   - What's well-done in this PR

   ## Recommended Action
   1. Fix critical issues first
   2. Address important issues
   3. Consider suggestions
   4. Re-run review after fixes
   ```

## Usage Examples:

**Full review (default):**
```
/pr-review-toolkit:review-pr
```

**Specific aspects:**
```
/pr-review-toolkit:review-pr tests errors
# Reviews only test coverage and error handling

/pr-review-toolkit:review-pr comments
# Reviews only code comments

/pr-review-toolkit:review-pr simplify
# Simplifies code after passing review
```

**Parallel review:**
```
/pr-review-toolkit:review-pr all parallel
# Launches all agents in parallel
```

## Agent Descriptions:

**comment-analyzer**:
- Verifies comment accuracy vs code
- Identifies comment rot
- Checks documentation completeness

**pr-test-analyzer**:
- Reviews behavioral test coverage
- Identifies critical gaps
- Evaluates test quality

**silent-failure-hunter**:
- Finds silent failures
- Reviews catch blocks
- Checks error logging

**type-design-analyzer**:
- Analyzes type encapsulation
- Reviews invariant expression
- Rates type design quality

**code-reviewer**:
- Checks CLAUDE.md compliance
- Detects bugs and issues
- Reviews general code quality

**code-simplifier**:
- Simplifies complex code
- Improves clarity and readability
- Applies project standards
- Preserves functionality

## Tips:

- **Run early**: Before creating PR, not after
- **Focus on changes**: Agents analyze git diff by default
- **Address critical first**: Fix high-priority issues before lower priority
- **Re-run after fixes**: Verify issues are resolved
- **Use specific reviews**: Target specific aspects when you know the concern

## Workflow Integration:

**Before committing:**
```
1. Write code
2. Run: /pr-review-toolkit:review-pr code errors
3. Fix any critical issues
4. Commit
```

**Before creating PR:**
```
1. Stage all changes
2. Run: /pr-review-toolkit:review-pr all
3. Address all critical and important issues
4. Run specific reviews again to verify
5. Create PR
```

**After PR feedback:**
```
1. Make requested changes
2. Run targeted reviews based on feedback
3. Verify issues are resolved
4. Push updates
```

## Notes:

- Agents run autonomously and return detailed reports
- Each agent focuses on its specialty for deep analysis
- Results are actionable with specific file:line references
- Agents use appropriate models for their complexity
- All agents available in `/agents` list
