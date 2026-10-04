# Playwright CLI Reference

Use the already installed `playwright-cli` on PATH. On this workstation its
installation owner is Homebrew Core; do not use `npx` or npm as an automatic
fallback. Pass the exact named session directly with native `-s=<owned-session>` on
every command; replace `task-review` in the examples with the current task's reserved name.
No wrapper, environment-selected session or permanent alias is needed.

```text
playwright-cli --help
playwright-cli -s=task-review snapshot
```

If the command is absent, stop and report the missing host capability;
installation belongs to a separately authorized software task. Preserve the
complete original wrapper as source material, not an automatic downloader.
For a new local session, use the installed Chrome channel with `--browser chrome`;
do not install a browser as a fallback.

## Core

```text
playwright-cli -s=task-review open https://example.com --browser chrome
playwright-cli -s=task-review close
playwright-cli -s=task-review snapshot
playwright-cli -s=task-review click e3
playwright-cli -s=task-review dblclick e7
playwright-cli -s=task-review type "search terms"
playwright-cli -s=task-review press Enter
playwright-cli -s=task-review fill e5 "user@example.com"
playwright-cli -s=task-review drag e2 e8
playwright-cli -s=task-review hover e4
playwright-cli -s=task-review select e9 "option-value"
playwright-cli -s=task-review upload ./document.pdf
playwright-cli -s=task-review check e12
playwright-cli -s=task-review uncheck e12
playwright-cli -s=task-review eval "document.title"
playwright-cli -s=task-review eval "el => el.textContent" e5
playwright-cli -s=task-review dialog-accept
playwright-cli -s=task-review dialog-accept "confirmation text"
playwright-cli -s=task-review dialog-dismiss
playwright-cli -s=task-review resize 1920 1080
```

## Navigation

```text
playwright-cli -s=task-review go-back
playwright-cli -s=task-review go-forward
playwright-cli -s=task-review reload
```

## Keyboard

```text
playwright-cli -s=task-review press Enter
playwright-cli -s=task-review press ArrowDown
playwright-cli -s=task-review keydown Shift
playwright-cli -s=task-review keyup Shift
```

## Mouse

```text
playwright-cli -s=task-review mousemove 150 300
playwright-cli -s=task-review mousedown
playwright-cli -s=task-review mousedown right
playwright-cli -s=task-review mouseup
playwright-cli -s=task-review mouseup right
playwright-cli -s=task-review mousewheel 0 100
```

## Save as

```text
playwright-cli -s=task-review screenshot
playwright-cli -s=task-review screenshot e5
playwright-cli -s=task-review pdf
```

## Tabs

```text
playwright-cli -s=task-review tab-list
playwright-cli -s=task-review tab-new
playwright-cli -s=task-review tab-new https://example.com/page
playwright-cli -s=task-review tab-close
playwright-cli -s=task-review tab-close 2
playwright-cli -s=task-review tab-select 0
```

## DevTools

```text
playwright-cli -s=task-review console
playwright-cli -s=task-review console warning
playwright-cli -s=task-review requests
playwright-cli -s=task-review run-code "async page => await page.waitForTimeout(1000)"
playwright-cli -s=task-review tracing-start
playwright-cli -s=task-review tracing-stop
```

## Sessions

Use a named session to isolate work:

```text
playwright-cli -s=task-todo open https://demo.playwright.dev/todomvc --browser chrome
playwright-cli -s=task-todo snapshot
```

The session is an explicit argument to the original CLI. Preserve all other
sessions; do not create an alias or environment wrapper merely to select it.
