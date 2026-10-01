---
name: ci-fixer
description: Use when investigating failing CI across GitHub Actions, GitLab CI, CircleCI, Buildkite, or a local reproduction. Not for monitoring or claiming a hosted result from local tests.
---

# CI Fixer

Host adaptation notice (1 October 2026): based on Warp's full `diagnose-ci-failures` at `warpdotdev/common-skills` commit `69b4753651ab7fab518c82be087b9f1d5b966631`. Discovery, absent plan/fix/create tool references, provider scope, truthful pending/local results and no-prompt authority are adapted; the complete diagnostic workflow and examples remain.

Resolve the exact repository, change/ref, provider, job and commit before inspection. Use installed native CLIs with closed input, their no-prompt mode and a caller-owned deadline that terminates only owned children; GitHub uses `GH_PROMPT_DISABLED=1`, GitLab uses `GLAB_NO_PROMPT=1`. An unchanged authentication failure stops without login or scope escalation. Reading logs does not authorize reruns, remote writes, secret disclosure, installing tools or editing source. Respect the user's selected action and the repository's existing plan/CI owner; a diagnosis-only request produces a recommendation, not implementation.

Programmatically diagnose CI failures for a PR and generate a plan to fix them.

## Overview

This skill provides a deterministic workflow to check CI status for a PR, extract failure logs, analyze errors, and create a plan (not code changes) to resolve issues. The output is always a plan document that can be reviewed before execution.

## Workflow

### 1. Verify PR exists for current branch

Get the current branch and check if a PR exists:

```bash
# Get current branch
git branch --show-current

# Check for PR
GH_PAGER=cat gh pr view <branch-name> --json number,title,url,state
```

If no PR exists, report that result and diagnose supplied branch/job evidence when available. Do not create a PR just to make diagnosis work; a separately requested PR uses the existing native workflow.

### 2. Check CI status

Fetch the status of all CI checks:

```bash
GH_PAGER=cat gh pr view <branch-name> --json statusCheckRollup
```

Parse the output to identify:
- Completed checks vs. in-progress checks
- Successful checks
- Failed checks with their names and details URLs

If CI is still running, distinguish completed failures/successes from pending checks. Diagnose available failures now, label missing final logs, and keep current run handles; do not restart or poll indefinitely to manufacture completion.

### 3. Extract failure logs

For each failed check, pull the logs using the run ID from the status check:

```bash
GH_PAGER=cat gh run view <run-id> --log-failed
```

Focus on extracting:
- Error messages and their locations (file paths, line numbers)
- Compilation errors (unused imports, type mismatches, etc.)
- Linting/clippy errors with specific lint names
- Test failure messages and stack traces
- Build failures and their root causes

### 4. Categorize errors

Group errors by type:
- **Formatting issues**: `cargo fmt` failures
- **Linting issues**: `cargo clippy` warnings/errors
- **Compilation errors**: Type errors, missing imports, signature mismatches
- **Test failures**: Failing tests with their names and failure reasons
- **Platform-specific issues**: WASM, Linux, macOS, Windows-specific failures

### 5. Generate fix plan

Write the diagnosis and proposed fix in the existing repository task/plan carrier or inline; no `create_plan` tool is required. Include:
- **Problem Statement**: Summary of failing checks
- **Current State**: What errors were found and where
- **Proposed Changes**: Specific fixes needed for each error category
- **Validation Steps**: Commands to verify fixes (fmt, clippy, tests, presubmit)

For a requested implementation, use the repository's actual formatter, tests and build commands. No `fix-errors` Skill is required. Verify the original failure and focused regression before claiming a fix.

## Important Notes

- **GitHub CLI paging**: Set `GH_PAGER=cat` on every `gh` invocation. The GitHub CLI does not support `--no-pager` as a global option; `GH_PAGER` and `PAGER` are its documented paging controls
- **Always create a plan first**: Never make code changes directly. Generate a plan for user review
- **Check test status in CI**: Keep local and hosted results separate. A local failure is local evidence even when CI passed; compare exact commits/environments and do not suppress the failure or invent hosted acceptance.
- **Unrelated test failures**: If tests passed in CI but fail locally, they may be environment-specific or flaky
- **Multiple error types**: Fix one category at a time (e.g., all clippy errors before tests)
- **Use the actual owner**: Keep existing repository/tool authority; this complete procedure replaces the former missing `gh-fix-ci` route rather than requiring another Skill.

## Common CI Check Names

- `Formatting + Clippy (MacOS)`
- `Formatting + Clippy (Linux)`
- `Run MacOS tests`
- `Run Linux tests`
- `Run Windows tests`
- `Check CI results` (summary check)
- `WASM build`

## Example Commands

**Get PR status with details:**
```bash
GH_PAGER=cat gh pr view --json number,title,state,statusCheckRollup
```

**Get logs from specific failed run:**
```bash
GH_PAGER=cat gh run view 12345678 --log-failed
```

**Check for specific error in logs:**
```bash
GH_PAGER=cat gh run view 12345678 --log-failed 2>&1 | grep -A 5 "error:"
```

## Other providers and local failures

The GitHub commands above apply only to GitHub Actions. For GitLab, CircleCI or Buildkite, bind the exact native pipeline/job/details URL and use an already authorized read interface; never treat an external URL as an Actions run. If that reader or log is unavailable, preserve the URL and hold only that evidence instead of logging in or starting a new integration.

For a supplied local log, retain its exact command, cwd, commit and execution context. Classify dependency/cache/secret/infra/timeout/configuration failures separately from product regressions, reproduce when practical, and preserve the original source or lockfiles. A generated projection is repaired at its declared generator. Pending or truncated output is not an empty failure list. Local checks cannot prove hosted CI, installation or release acceptance.
