# Session 2026‑07‑15 – Front‑end & Workbench Fixes

During this session we discovered that the **Homebrew‑installed** `hermes-agent` package does **not** contain the Electron desktop bundle nor the Workbench binaries. The command `hermes desktop` therefore failed with:
```
Desktop GUI source not found at: /opt/homebrew/Cellar/hermes-agent/2026.7.7.2/libexec/lib/python3.14/site-packages/apps/desktop
```
The fix was to run the internal installer provided by the project:
```bash
hermes setup --install-desktop
hermes setup --install-workbench
```
These commands download, build, and place the desktop app under `~/.hermes/hermes-agent/apps/desktop` and the workbench executables under `~/agentic/bin`.

Key take‑aways added to the skill:
- Activate the **project‑specific** virtual environment (`~/.hermes/hermes-agent/venv`) instead of the Homebrew celler one.
- Ensure `PATH` includes both `~/.hermes/hermes-agent/venv/bin` and `~/agentic/bin`.
- After installation, `hermes desktop` works because the hermes entry point now resolves to the venv that contains the `apps/desktop` directory.

These notes are kept here for future reference and for the skill’s `references/` directory.
