---
name: agent-workstation-status
description: Use when checking local software maintenance status.
---
# Local Software Maintenance Status

Identify the requested software and its installation owner before running checks.
Use that owner's native inventory, version and diagnostic commands. Read project
version constraints from the owning project; a global newer version does not
authorize changing them.

Distinguish installed version, channel evidence, project constraints and functional
health. Local metadata or a successful command proves only its stated scope.
When a manager has multiple libraries, resolve the root backing the actual consumer
from its configured deployment or an installed link and pass that root explicitly.
An empty default library says nothing about a separately deployed library.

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
