---
name: hermes-frontend
description: "Front‑end options for Hermes Agent (Electron GUI, Ink TUI, CLI, web dashboard, IDE integration)."
version: 1.0.0
author: Hermes Agent Community
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [hermes, frontend, ui, electron, tui, cli]
    homepage: https://github.com/NousResearch/hermes-agent
---

# Hermes Front‑end Overview

Hermes Agent provides several user‑interface surfaces to suit different workflows:

- **Native Electron desktop app** – invoked with `hermes desktop` or `hermes gui`.  A full‑featured graphical UI built on Chromium/Node.js, offering menus, panes, drag‑and‑drop, and native window management.
- **Ink TUI** – invoked with `hermes tui`.  A rich terminal UI built on React‑Ink that gives interactive panes, mouse support and hot‑keys while staying inside the terminal.
- **Core CLI** – plain `hermes` command.  Stateless, script‑friendly, ideal for automation or piping.
- **Web dashboard** – a browser‑based control panel served locally (`hermes dashboard`), useful for remote access or when you prefer a browser.
- **IDE integration server (ACP)** – runs an HTTP API that IDE extensions (VS Code, Zed, JetBrains) talk to, enabling in‑editor chat, command execution and file browsing.

## Choosing the Right Surface

| Scenario | Recommended UI |
|----------|----------------|
| Full‑screen work, visual configuration, media preview | **Electron GUI** |
| Working primarily in the terminal, need quick keyboard shortcuts | **Ink TUI** |
| Automation scripts / CI pipelines | **Core CLI** |
| Remote machine without X/GUI | **Web dashboard** (access via browser) |
| Integrated development inside an IDE | **ACP server** |

---

## Pitfalls & Tips

- The Electron app requires macOS 12+ / Windows 10+ / a recent Linux distribution with a working X/Wayland compositor.
- The Ink TUI may not render some Unicode symbols on very old terminal emulators; use a modern iTerm2/Alacritty.
- When launching the web dashboard, ensure the port (default 8080) is not blocked by a firewall.
- ACP server runs on localhost by default; expose it only on trusted networks.

---

## References

- `references/frontend-overview.md` – concise cheat‑sheet for quick lookup.
