---
name: "playwright"
description: "Use when a task requires terminal-driven browser automation for navigation, interaction, snapshots, screenshots, data extraction, or UI-flow debugging through an installed Playwright CLI."
---

# Playwright CLI Skill

Drive a real browser with the installed `playwright-cli` directly. Complete publisher and earlier host-wrapper source remain retained; the current workflow does not run a Shell wrapper or install software.
Treat this skill as CLI-first automation. Do not pivot to `@playwright/test` unless the user explicitly asks for test files.

## Runtime preflight and installation owner

Check the installed executable and version before proposing commands:

```bash
command -v playwright-cli
playwright-cli --version
```

On this workstation Homebrew Core owns stable `playwright-cli`. If it is absent, stop and report the missing host capability; do not invoke `npx`, install an npm-global copy, or install a browser as a task fallback. Use an already installed browser channel; `--browser chrome` selects this workstation's Chrome without fetching a new browser.

## Native named sessions

Resolve the original installed CLI through the host's current installation
owner. Choose a unique task-owned session and pass `-s=<name>` directly on
every command. This is the CLI's native session selector; no environment
wrapper or permanent alias is needed. Preserve other Agent sessions and close
only the exact owned session at the end.

## Quick start

This example assumes `task-diagram-review` is the exact session reserved for
the current task; replace it and every page/element reference with observed
values. Run commands from a task-owned output directory and use the permitted
native automation route for that task.

```text
playwright-cli -s=task-diagram-review open https://playwright.dev --browser chrome
playwright-cli -s=task-diagram-review snapshot
playwright-cli -s=task-diagram-review click e15
playwright-cli -s=task-diagram-review type "Playwright"
playwright-cli -s=task-diagram-review press Enter
playwright-cli -s=task-diagram-review screenshot
playwright-cli -s=task-diagram-review close
```

All examples below require the same explicit native `-s=<owned-session>`
selector; they do not authorize using the default shared session, opening a
browser or an account page, submitting forms, or capturing private content.
Current task and consumer tool permissions still govern the actual action.

## Core workflow

1. Open the page.
2. Snapshot to get stable element refs.
3. Interact using refs from the latest snapshot.
4. Re-snapshot after navigation or significant DOM changes.
5. Capture artifacts (screenshot, pdf, traces) when useful.

Minimal loop:

```text
playwright-cli -s=task-review open https://example.com --browser chrome
playwright-cli -s=task-review snapshot
playwright-cli -s=task-review click e3
playwright-cli -s=task-review snapshot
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

```text
playwright-cli -s=task-review open https://example.com/form --browser chrome
playwright-cli -s=task-review snapshot
playwright-cli -s=task-review fill e1 "user@example.com"
playwright-cli -s=task-review fill e2 "password123"
playwright-cli -s=task-review click e3
playwright-cli -s=task-review snapshot
```

### Debug a UI flow with traces

```text
playwright-cli -s=task-review open https://example.com --headed --browser chrome
playwright-cli -s=task-review tracing-start
# ...interactions...
playwright-cli -s=task-review tracing-stop
```

### Multi-tab work

```text
playwright-cli -s=task-review tab-new https://example.com
playwright-cli -s=task-review tab-list
playwright-cli -s=task-review tab-select 0
playwright-cli -s=task-review snapshot
```

## Complete retained wrapper source

`scripts/playwright_cli.sh` is a full preserved source resource, not the
current executor. Its original `npx` downloader is not invoked here. Use original `playwright-cli --help` and its native
`-s=<owned-session>` command shape instead; no `npx`, wrapper, permanent alias
or second installation is needed.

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
