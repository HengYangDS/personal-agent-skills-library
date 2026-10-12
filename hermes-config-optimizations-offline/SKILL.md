---
name: hermes-config-optimizations-offline
description: "Guidelines for optimizing Hermes Agent for offline, local‑first usage on macOS without external API keys."
version: 1.0.0
author: Hermes Agent (generated)
license: MIT
tags: ["hermes", "offline", "configuration", "optimization"]
---

# Overview
This skill captures the best‑practice steps to configure Hermes Agent for a fully offline workflow. It removes unnecessary external toolsets, lowers logging verbosity, adjusts compression, and ensures the gateway is running.

# Steps
1. **Toolset reduction** – keep only local‑capable toolsets:
   ```yaml
   toolsets:
     - hermes-cli
     - terminal
     - file
     - browser
     - vision
     - delegation
     - cron
     - memory
     - todo
   ```
2. **Logging** – set `logging.level` to `WARN` to suppress routine INFO messages.
3. **Compression** – increase `compression.target_ratio` to `0.3` to retain more context while still compressing.
4. **Agent limits** – lower `agent.max_turns` to `100` and `agent.reasoning_effort` to `low` for faster, lightweight reasoning.
5. **Gateway** – ensure the Hermes gateway is supervised by `launchd` and set `gateway.max_cpu` to `0` (unlimited) if CPU resources allow.
6. **Browser** – optionally reduce `browser.inactivity_timeout` to `60` s for faster cleanup.
7. **Display** – disable progress UI (`display.tool_progress: none`) to reduce UI overhead.
8. **Verification** – run `hermes doctor --fix` after changes to confirm health.

## Pitfalls

## PATH configuration for Homebrew
To resolve `brew doctor` PATH warnings, ensure `/opt/homebrew/bin` is the first entry in `$PATH`. Add the export line to `~/.zprofile` (not `.zshrc`) and comment out duplicate entries. Then re‑source the file and run `brew doctor` to confirm.

See `references/path-warning.md` for the full command sequence and verification output.
- Setting `agent.max_turns` too low may truncate very long multi‑step plans; increase back to `150` if needed.
- `compression.target_ratio` values above `0.4` can cause memory bloat; keep ≤ 0.35 for typical workloads.
- Disabling `display.tool_progress` removes visual feedback; re‑enable if debugging complex browser interactions.

# References
- See `references/diagnostic-summary.md` for a concrete diagnostic run and the exact commands used in this session.

# User Interaction Preference
The user prefers concise, direct Chinese answers with minimal filler. When this skill is used, keep responses brief and avoid extraneous explanations unless explicitly requested.
