# Playwright CLI Workflows

Use the installed `playwright-cli` and snapshot often.
Pass the exact task-owned session directly on every native command; no alias or
Shell wrapper is required. Replace `task-review`, `task-marketing` and
`task-checkout` in the examples with their exact reserved task names.
Run each task from a task-owned output directory and leave other sessions and
artifacts untouched.
Use a unique named session and close only that session when the task ends;
never use `close-all` or `kill-all` as routine cleanup.

## Standard interaction loop

```text
playwright-cli -s=task-review open https://example.com --browser chrome
playwright-cli -s=task-review snapshot
playwright-cli -s=task-review click e3
playwright-cli -s=task-review snapshot
```

## Form submission

```text
playwright-cli -s=task-review open https://example.com/form --headed --browser chrome
playwright-cli -s=task-review snapshot
playwright-cli -s=task-review fill e1 "user@example.com"
playwright-cli -s=task-review fill e2 "password123"
playwright-cli -s=task-review click e3
playwright-cli -s=task-review snapshot
playwright-cli -s=task-review screenshot
```

## Data extraction

```text
playwright-cli -s=task-review open https://example.com --browser chrome
playwright-cli -s=task-review snapshot
playwright-cli -s=task-review eval "document.title"
playwright-cli -s=task-review eval "el => el.textContent" e12
```

## Debugging and inspection

Capture console messages and network activity after reproducing an issue:

```text
playwright-cli -s=task-review console warning
playwright-cli -s=task-review requests
```

Record a trace around a suspicious flow:

```text
playwright-cli -s=task-review tracing-start
# reproduce the issue
playwright-cli -s=task-review tracing-stop
playwright-cli -s=task-review screenshot
```

## Sessions

Use sessions to isolate work across projects:

```text
playwright-cli -s=task-marketing open https://example.com --browser chrome
playwright-cli -s=task-marketing snapshot
playwright-cli -s=task-checkout open https://example.com/checkout --browser chrome
```

Explicit native session arguments keep each operation bound to its exact task.
Preserve all other sessions and do not use a shared default.

## Configuration file

By default, the CLI reads `.playwright/cli.config.json` from the current directory. Use `--config` to point at a specific file.

Minimal example:

```json
{
  "browser": {
    "launchOptions": {
      "headless": false
    },
    "contextOptions": {
      "viewport": { "width": 1280, "height": 720 }
    }
  }
}
```

## Troubleshooting

- If an element ref fails, run `playwright-cli -s=task-review snapshot` again and retry.
- If the page looks wrong, re-open with `--headed` and resize the window.
- Pass the owned `-s=<session>` on every command. When a flow depends on
  prior state, reuse that same reserved session; never fall back to the default.
