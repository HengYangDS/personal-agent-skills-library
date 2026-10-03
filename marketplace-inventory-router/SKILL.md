---
name: marketplace-inventory-router
description: Use when discovering, auditing, or comparing Codex plugins and marketplace capabilities before an install, enablement, or update decision.
---

# Marketplace Inventory Router

Inventory the current Codex consumer's plugin marketplaces and compare exact candidates before a requested lifecycle decision. This is a maintained Codex-specific native procedure, not an upstream Skill whose ancestry has been established. Its schema/commands are grounded in the complete Apache-2.0 [official plugin CLI source](references/codex-plugin-contract/codex-rs/cli/src/plugin_cmd.rs) at `openai/codex` stable `rust-v0.160.0`, commit `a956835d020762cb2b570053af06f643a11c0ecc`; original LICENSE and NOTICE are retained.

## Resolve the actual consumer

1. Identify whether the request concerns Desktop, a standalone CLI or an IDE/ACP executable. Resolve that executable, HOME, native configuration and allowed marketplace choices. Different consumers can use different versions or stores; do not report a standalone CLI result as running-Desktop acceptance.
2. Inspect the original `plugin list --help` and `plugin marketplace list --help` when the installed contract differs. Preserve disabled choices, native plugin owners and authentication boundaries. Do not edit configuration, initialize accounts or enable plugins as an inventory side effect.
3. Select a bounded read scope. A named local marketplace can be read with `--marketplace <exact-name>` without claiming remote-catalog authorization. Remote discovery may need the exact consumer's supported authentication; a denied or unavailable route remains a coverage gap, not permission to read Keychain contents or retry unchanged failures.

## Read native inventory

Use the resolved original executable, closed stdin and an appropriate caller-owned deadline. These are read-only queries, not installation commands:

```bash
codex plugin marketplace list --json
codex plugin list --available --json
codex plugin list --marketplace <exact-name> --available --json
```

The actual path replaces `codex`; the named marketplace is not guessed from a cache folder. Retain complete JSON output in the current task's evidence scope, then parse it. Check exit/error outcomes before interpreting an empty list.

- `installed` includes installed rows, including disabled ones. Report `enabled` separately.
- `available` includes uninstalled candidates only with `--available --json`; without that option it is empty by query scope. That is not an empty-marketplace finding.
- Join by exact `pluginId`, not display name. Distinct marketplaces can publish the same name; preserve `marketplaceName`, source type, version/ref/SHA and actual path when present.
- Source variants are `local`, `git`, `git-subdir`, `npm` and `remote`. A remote ID is not a local package path; a selected ref is not necessarily the latest stable release.
- `installPolicy` describes availability/default installation, not user approval to mutate. `authPolicy` (`ON_INSTALL` or `ON_USE`) describes when authorization is required, not whether it works for the current identity/endpoint.
- Marketplace load/configuration failures and unavailable remote routes belong in coverage gaps. A cache directory does not prove installation, enablement, freshness or callability.

## Inspect a candidate completely

Resolve the exact publisher/source revision and full descriptor, Skills, references, scripts, hooks, MCP/tools, runtime requirements, notices and permissions. Compare their actual task with already installed capabilities. A same-name standalone Skill is a candidate for content comparison, not ancestry proof.

Use original available readers and official fixed source bytes; do not execute a candidate helper, hook or installer to inventory it. Avoid persisting secret-bearing URLs or private account/configuration content. Inspect current stable release information separately from a pinned-ref check.

## Recommend or defer

For each meaningful candidate report the user task, exact source/ID, complete-content status, existing overlap, maintenance/runtime requirements, account and cost implications, permissions, affected consumer and rollback. Recommend one scoped action or retain the current owner when no useful improvement is established. Catalog popularity and badges are supporting signals only.

Inventory authorization does not authorize add/remove/enable/upgrade/login. If a lifecycle change is requested, use the consumer's native plugin owner, or the original shared Skills Manager for standalone managed packages; preview exact target effects and preserve full sources/choices. Never add a second curator database, synchronizer or global library exposure to make an inventory look complete.

## Completion

Return installed/enabled/candidate states, exact checked consumer/marketplace scope, source-backed decisions and unverified routes. Native catalog discovery, complete reads, a useful task, spontaneous selection and running GUI acceptance are separate claims. This procedure does not promise a remote catalog is available merely because local reads passed.
