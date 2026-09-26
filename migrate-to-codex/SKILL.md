---
name: migrate-to-codex
description: Use when importing Claude Code, Claude Cowork, or Cursor setup or work into Codex; not for model migrations or ordinary Codex config edits.
---

# Migrate to Codex

Use the native import flow as the default owner. The publisher's older scripted migrator is retained as source evidence, not an automatically authorized execution path.

## Route

1. In the desktop app, use **Settings > Import** (or **General > Import other agent setup**). In a new local interactive Codex CLI session, use `/import` for Claude Code or Cursor. CLI `/import` is unavailable during a running task, in a remote session, or while connected to a local app-server daemon.
2. Before selecting items, inventory the source, exact target parent and directory, existing target content, protected data, and rollback. Select only the requested project and item types. Import does not change the source agent setup; it may write Codex targets.
3. Review imported permissions, skills, hooks, MCP authentication, plugins, model choices, and command placeholders before relying on them. Do not copy credentials, widen scopes, enable hooks, or overwrite unrelated content as automatic recovery.
4. After import, verify the destination paths, controlled file inventory and hashes, preserved content, and the actual Codex consumer. Separate imported items from manual-review and unverified items.

## When the native flow is unavailable

Do not silently invoke the retained legacy helper or the experimental app-server import API. If scripted offline migration is explicitly required, first assess the helper against current official docs, a controlled dry-run, exact write scope, and rollback; treat it as a separate candidate, not the default owner.

Source: [OpenAI import documentation](https://learn.chatgpt.com/docs/import).
