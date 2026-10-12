---
name: hermes-frontend-setup
description: "Setup and troubleshoot Hermes Agent's desktop (Electron) UI and Agentic Workbench on macOS."
version: 0.1.0
author: "Auto-generated from session"
license: MIT
---

# Hermes Front‑end & Workbench Setup

This skill captures the common steps and pitfalls for getting the **Hermes desktop GUI** (Electron app) and the **Agentic Workbench** usable on a macOS workstation.

## Prerequisites
- **Note**: The `hermes config` sub‑command does not have a `get` action; use `hermes config show` or `hermes config edit` instead.
- Homebrew installation of `hermes-agent` (already present).
- Python 3.14 environment provided by the Homebrew formula.

## Installation Steps
1. **Activate the internal virtual environment and register entry points**
   ```bash
   # Activate the Hermes‑Agent specific virtual environment that Homebrew creates
   cd ~/.hermes/hermes-agent
   source venv/bin/activate
   pip install -e '.[all]'
   ```
   This creates the `hermes`, `hermes desktop`, `hermes gui`, and all `agent‑*` executables in `venv/bin`.
2. **Install the Electron desktop app**
   ```bash
   hermes setup --install-desktop
   ```
   (Downloads/compiles the Electron bundle and places it under `~/.hermes/desktop`.)
3. **Install the Agentic Workbench binaries**
   The workbench is not bundled with the default Hermes installation and there is no `hermes setup --install-workbench` command. Obtain the workbench from its dedicated repository or release archive, then place the executables into `~/agentic/bin` and ensure that directory is on `$PATH`.

   ```bash
   # Example (replace URL with the actual latest release)
   curl -L -o workbench.tar.gz https://github.com/NousResearch/hermes-workbench/releases/download/v0.1.0/hermes-workbench-mac-arm64.tar.gz
   tar -xzf workbench.tar.gz -C ~/agentic/bin
   chmod +x ~/agentic/bin/agent-hermes-workbench-*
   ```

   After installing, verify with:
   ```bash
   agent-hermes-workbench-status --json
   ```

   No additional `hermes setup` step is required.
4. **Add the binaries to your shell PATH** (once, persistently):
   ```bash
   echo 'export PATH="$HOME/.hermes/venv/bin:$PATH"' >> ~/.zshrc   # or ~/.bashrc if you use Bash
   echo 'export PATH="$HOME/agentic/bin:$PATH"' >> ~/.zshrc
   source ~/.zshrc
   ```
5. **Verify the installation**
   ```bash
   hermes doctor --fix   # fixes any missing env vars
   hermes desktop        # should open the Electron UI
   agent-workbench-audit --json   # should return a green status JSON
   ```

## Pitfalls & Work‑arounds
- **`venv/bin/activate` not found** – The Homebrew formula ships the venv inside the Cellar path; `cd` into the `site‑packages` directory before sourcing.
- **`hermes desktop` reports "Desktop GUI source not found"** – Likely the desktop bundle was never installed. Run `hermes setup --install-desktop`.
- **`agent‑hermes‑workbench‑status` → command not found** – Ensure `~/agentic/bin` is on `$PATH` and that `hermes setup --install-workbench` has been run.
- **PATH changes not taking effect** – After editing `~/.zshrc`/`~/.bashrc`, reload the shell or run `source ~/.zshrc`.
- **`hermes doctor --fix` still reports missing entry point** – Re‑run `pip install -e '.[all]'` inside the venv to re‑register the scripts.

## References
- `references/setup-session-20260715.md` – session‑specific transcript and notes.
- `references/zshrc-guard.md` – guidelines for safe .zshrc modifications and exporting PATH/HERMES_DESKTOP.
- `references/hermes-config-usage.md` – explains proper hermes config subcommands and that `hermes config get` is invalid.

---
*End of skill*