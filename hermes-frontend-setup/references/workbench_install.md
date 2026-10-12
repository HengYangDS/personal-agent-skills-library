# Agentic Workbench installation (macOS, Apple Silicon)

The Agentic Workbench is **not** included in the standard Hermes installation. Follow these steps to install it manually:

1. **Download the latest release** (replace the version/tag with the appropriate one):
   ```bash
   curl -L -o workbench.tar.gz https://github.com/NousResearch/hermes-workbench/releases/download/v0.1.0/hermes-workbench-mac-arm64.tar.gz
   ```
2. **Extract the binaries into `~/agentic/bin`** (creates the executables `agent-hermes-workbench-*`):
   ```bash
   mkdir -p ~/agentic/bin
   tar -xzf workbench.tar.gz -C ~/agentic/bin
   chmod +x ~/agentic/bin/agent-hermes-workbench-*
   ```
3. **Add the directory to your `$PATH`** (persistent):
   ```bash
   echo 'export PATH="$HOME/agentic/bin:$PATH"' >> ~/.zshrc
   source ~/.zshrc
   ```
4. **Verify the installation**:
   ```bash
   agent-hermes-workbench-status --json
   ```
   A green JSON output indicates the workbench is ready.

> **Tip:** Keep the tarball or its checksum for future re‑installs. If you encounter an outdated binary, delete the old files from `~/agentic/bin` before extracting the new release.
