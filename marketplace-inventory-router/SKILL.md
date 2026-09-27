---
name: marketplace-inventory-router
description: Use when discovering, auditing, or comparing Codex plugins and marketplace capabilities before an install, enablement, or update decision.
---

# Marketplace Inventory Router

Use the current consumer's native inventory, not cache directories or a remembered catalog.

For Codex plugins, `codex plugin list --available --json` returns both installed plugins and uninstalled marketplace candidates. Without `--available`, the JSON `available` array is empty by query scope; do not infer that the marketplace has no candidates. Match exact `pluginId` values, because different marketplaces can publish the same name. Report installed, enabled, and available-to-install separately.

`authPolicy` states when authentication is required, not whether the exact consumer is authorized. Verify authorization with a supported read-only consumer check or mark it unverified. A cache directory does not prove installation, enablement, or authorization.

Before recommending a change, compare task fit, permissions, account needs, cost, and rollback. Inventory work is read-only: do not install, enable, update, or authenticate without an explicit request. For standalone Agent Skills, a same-name marketplace result is only a source lead; verify the complete package and revision before adoption.
