---
name: "playwright"
description: "Use when a task requires terminal-driven browser automation for navigation, interaction, snapshots, screenshots, data extraction, or UI-flow debugging through an installed Playwright CLI."
---


# Playwright CLI Skill

Drive a real browser from the terminal using the installed `playwright-cli`. The bundled wrapper delegates to that executable; it does not install software.
Treat this skill as CLI-first automation. Do not pivot to `@playwright/test` unless the user explicitly asks for test files.

## Runtime preflight and installation owner

Check the installed executable and version before proposing commands:

```bash
command -v playwright-cli
playwright-cli --version
```

On this workstation Homebrew Core owns stable `playwright-cli`. If it is absent, stop and report the missing host capability; do not invoke `npx`, install an npm-global copy, or install a browser as a task fallback. Use an already installed browser channel; `--browser chrome` selects this workstation's Chrome without fetching a new browser.

## Skill path (set once)

Resolve `SKILL_DIR` from the current agent's installed `playwright/SKILL.md` entry. Set it to the directory containing that file; do not infer another agent's Skill root or the project directory.

```bash
export PWCLI="${SKILL_DIR:?Set SKILL_DIR to this installed Skill directory}/scripts/playwright_cli.sh"
```

Choose a unique task-owned session name and pass `-s=<name>` on every command. If one caller-owned shell runs the entire loop, `PLAYWRIGHT_CLI_SESSION=<name>` can instead be exported for the wrapper. Do not reuse or close another task's session, and close only the exact owned session at the end.

## Quick start

Use the wrapper script. This example assumes `PW_SESSION` is a unique name chosen for the task; replace the page and element refs with observed values:

```bash
PW_SESSION="task-$(date +%s)-$$"
"$PWCLI" -s="$PW_SESSION" open https://playwright.dev --browser chrome
"$PWCLI" -s="$PW_SESSION" snapshot
"$PWCLI" -s="$PW_SESSION" click e15
"$PWCLI" -s="$PW_SESSION" type "Playwright"
"$PWCLI" -s="$PW_SESSION" press Enter
"$PWCLI" -s="$PW_SESSION" screenshot
"$PWCLI" -s="$PW_SESSION" close
```

For the snippets below, keep using the same task-owned `-s=<name>` or the wrapper's `PLAYWRIGHT_CLI_SESSION`; the examples show only task-specific arguments.

## Core workflow

1. Open the page.
2. Snapshot to get stable element refs.
3. Interact using refs from the latest snapshot.
4. Re-snapshot after navigation or significant DOM changes.
5. Capture artifacts (screenshot, pdf, traces) when useful.

Minimal loop:

```bash
"$PWCLI" open https://example.com
"$PWCLI" snapshot
"$PWCLI" click e3
"$PWCLI" snapshot
```

## When to snapshot again

Snapshot again after:

- navigation
- clicking elements that change the UI substantially
- opening/closing modals or menus
- tab switches

Refs can go stale. When a command fails due to a missing ref, snapshot again.

## Recommended patterns

### Form fill and submit

```bash
"$PWCLI" open https://example.com/form
"$PWCLI" snapshot
"$PWCLI" fill e1 "user@example.com"
"$PWCLI" fill e2 "password123"
"$PWCLI" click e3
"$PWCLI" snapshot
```

### Debug a UI flow with traces

```bash
"$PWCLI" open https://example.com --headed
"$PWCLI" tracing-start
# ...interactions...
"$PWCLI" tracing-stop
```

### Multi-tab work

```bash
"$PWCLI" tab-new https://example.com
"$PWCLI" tab-list
"$PWCLI" tab-select 0
"$PWCLI" snapshot
```

## Wrapper script

The wrapper script delegates to the already installed CLI and fails closed when it is absent:

```bash
"$PWCLI" --help
```

Direct `playwright-cli` is equivalent when the same named session and browser channel are used.

## References

Open only what you need:

- CLI command reference: `references/cli.md`
- Practical workflows and troubleshooting: `references/workflows.md`

## Guardrails

- Always snapshot before referencing element ids like `e12`.
- Re-snapshot when refs seem stale.
- Prefer explicit commands over `eval` and `run-code` unless needed.
- When you do not have a fresh snapshot, use placeholder refs like `eX` and say why; do not bypass refs with `run-code`.
- Use `--headed` when a visual check will help.
- For a new local session on this workstation, pass `--browser chrome` instead of invoking `install-browser` or relying on an unavailable default browser revision.
- Capture artifacts in a task-owned output directory and preserve other agents' browser sessions and files.
- Default to CLI commands and workflows, not Playwright test specs.
