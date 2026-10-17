---
name: agent-workstation-status
description: Use when checking local software maintenance status.
---

# Local Software Maintenance Status

Identify the requested software and its installation owner before running checks.
Use that owner's native inventory, version and diagnostic commands. Read project
version constraints from the owning project; a global newer version does not
authorize changing them.

Resolve product identity before accepting an update. Compare the installed
executable or package's real target, publisher repository, selected channel and
revision with the proposed release. A matching command or package name, a
registry's `latest` tag or a larger version alone does not establish that
relationship. If Skills Manager owns a registry-linked package's source, use its
selected source binding and complete package manifest, not a same-name registry
entry. Keep one source owner; preserve native command links during an update and
withdraw them before retiring their source. An unresolved publisher or product
mismatch does not qualify as an update: leave the installation unchanged, report
the mismatch and continue independent maintenance. A deliberate source or product
migration is a separate authorized operation, not a registry update.

For Python-based tools, the environment that counts is the one the running
process loaded. Follow the launcher or shim to its interpreter, or read
`lsof -p <pid>` for site-packages. A repo-local `venv`/`.venv` may be stale or
test-only, and package operations there change nothing at runtime. Resolve
this before any version report or upgrade.

Distinguish installed version, channel evidence, project constraints and functional
health. Local metadata or a successful command proves only its stated scope.
For a Manager inventory of deployed Skills, resolve the consumer's managed
Skill links (Codex: `$HOME/.codex/skills`) and group their canonical package
parents: the physical directory containing the complete Skill packages. Run
the installed `manage-skills` resolver and pass that physical Skills directory
as `--skills-root`, not its parent or external-state namespace. Require native
`repo status.skills_dir` to resolve to the same directory before interpreting
`skills list` or `skills status`. If no managed link or matching native root
can be resolved, report that consumer inventory as unverified.

An Agent's detected or installed flag may reflect only a directory. Resolve its
actual executable or App and native Skill reader; distinguish shared roots,
plugin-owned sources, independently installed copies and Manager deployments.
Zero explicit deployments does not prove the Agent has no Skills. Do not overwrite
foreign entries or enable an unused Agent merely to make coverage counts uniform.

On macOS, a `codesign --verify` failure inside a constrained sandbox is not by
itself proof that the installed bytes are damaged. Bind the exact file hash and
verification context; use an already authorized native host read-only check when
available, or mark the signature unverified. Do not weaken the sandbox or reinstall
as automatic recovery.

Report unknowns, observation time and the next concrete action without a global
healthy verdict. Preview changes and check consumers before mutation or retirement.

Workstation is a legacy optional reader, not a machine-wide authority or a required
dependency. Do not route every request through it. Repository governance, routes,
credentials, sessions and application lifecycle remain with their respective owners.
Do not invoke retired controllers, invent periodic monitoring, or change unrelated
configuration to make a check pass.
