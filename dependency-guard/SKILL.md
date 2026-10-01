---
name: dependency-guard
description: Use when assessing, adding, upgrading, replacing or pruning dependencies, package tools, SDKs, CI actions and container images; check exact registry/source identity, install effects, resolver compatibility and advisory evidence. Not for global installation or account setup without the owning task.
---

# Dependency Guard

Host adaptation (1 October 2026): retains the complete `dependency-guard` seven-step decision workflow, identity/install-surface rules, advisory/major-upgrade checks and all references/examples from `soumyaRauth/skills-hub` fixed commit `04afa1acf361dd21e8480d1e75e345d2b84120f1`, with its MIT notice. No stable release was observed. Automatic ecosystem state/memory, forced interruption, installation advice, unqualified dry-runs and entry scope are adapted; raw originals remain source evidence.

> **Should this dependency come in — and is it the one we think it is?**

Most dependencies arrive as a side effect. A request's obvious implementation
is `npm install x`, and that is the whole review it gets. Each one is a lasting
grant: code nobody here wrote runs in the build, frequently at install time; its
transitive tree grows without anyone deciding it should; and a mistyped or
invented name installs somebody else's package.

Coding agents sharpen all three. They reach for a library by reflex, including
for eight lines of code. And they occasionally name packages that do not exist,
which is exactly the gap a squatter registers into.

The deliverable is a decision, not an audit:

```
DEPENDENCY  lodash — debounce for the customer search box
DECISION    USE EXISTING
WHY         The need is one function. src/lib/timing.js already holds throttle();
            a 9-line debounce beside it covers this without a new package.
```

## Activation

**Engage when** the work would add a dependency (a package, SDK, framework,
build or CLI tool, GitHub Action, container base image), replace one with
another, or upgrade one across a major version. Also engage when someone asks
*which library should we use* or *should we add X*, or when a diff adds entries
to a manifest or lockfile.

**Scale to the actual change.** Existing routine patch/minor updates with no new transitive packages, install scripts or breaking/security note can use a concise check; verify those facts instead of assuming them from the version number. Requested pruning still needs caller/import and resolver evidence, but does not become a new-package admission. Tool alignment preserves its current installation owner.

## Host scope and effects

Resolve the exact package/project, registry, native installation owner, version/range, target runtime and current policy before commands. Existing code/platform/dependency first; an eight-line known routine may not need another package, but no custom manager, framework or vendor patch is implied. Homebrew-first applies to host software, while repository locks and Python compatibility stay with the project owner.

Use a short decision proportional to risk; use the source decision labels below as reported recommendations, not a new control plane. Known vulnerabilities, unresolved identity or missing critical evidence hold the affected install until an actual supported choice/authorization exists. Do not repeat unchanged auth failures, start login, weaken settings or request a password to make a check pass.

Use current available native tools or relevant existing Skills for caller impact, tests and releases; missing upstream sibling names do not require installing the Skills Hub ecosystem. Keep findings in the existing requested carrier. Never create `.project-compass`, `.proofbuild`, `.agent-investigation`, a new progress ledger or `~/.skills-hub/lessons` as a side effect; memory writes require a separate explicit request.

Read-only metadata queries and planned resolver effects are different. A resolver dry-run may populate caches, fetch packages or execute metadata/build code. Use an owned isolated workspace and script/backend controls before any effectful rehearsal; declare the actual effects, preserve live files and clean only exact owned residue. A network advisory query is not a package install; it still needs authorized non-secret input and a deadline.

## Non-negotiable rules

1. **Never invent registry facts.** Versions, release dates, maintainers,
   download counts, advisory identifiers, licenses and transitive counts come
   from output actually read: registry metadata, a dry run, the lockfile diff,
   the ecosystem's audit tool. Anything else is `UNVERIFIED`. A plausible number
   is worse than none, because it is the one that gets repeated.
2. **Resolve the name before anything installs it.** Confirm the exact name
   exists in the registry this project uses, from the publisher expected, with a
   repository that matches the project it claims to be. A name that does not
   resolve is `DON'T ADD` until a human confirms it. Names that sound right and
   do not exist are precisely what squatters register.
3. **Necessity first.** Before evaluating any package, climb the ladder:
   already in this codebase → standard library or platform → an installed
   dependency → a few lines of code → only then something new. Say which rung
   held.
4. **Report the install surface.** `preinstall`, `install`, `postinstall` and
   `prepare` scripts, native builds, and binaries fetched at install time run
   with the developer's and CI's privileges. Whenever they are present, they are
   in the decision.
5. **Count from the lockfile, not from memory.** Transitive growth is measured
   from a dry run or the lockfile diff. When the environment cannot produce one,
   say so.
6. **Follow the house policy.** Range style, lockfile presence, CI actions
   pinned by commit SHA, private registries and scopes: a new entry does what the
   repository already does. A mismatch is a finding.
7. **Read-only until the decision.** Use admitted metadata queries and effect-reviewed isolated resolver checks only. Never install something "to try it", edit a live manifest ahead of the decision, or install globally. The install is the requested work. It happens after the
   decision, and not after a `DON'T ADD` unless the user says so.
8. **Short.** The decision fits on a screen. Detail is available when asked for.
9. **A known vulnerability stops the install.** Before anything installs, check
   advisories for the exact version that would resolve and for every package it
   would add (`references/ecosystem-commands.md`, *Advisories before install*).
   A known advisory means `ASK BEFORE INSTALL`: list the exact finding, affected version/scope and a supported patched alternative. Follow the current native authority and already explicit choice; do not repeatedly ask an equivalent resolved decision. Install only on an explicit yes
   to that list. Silence, a general "go ahead" given before the advisories were
   shown, or an earlier yes for another package is not a yes. Advisories that
   were already in the project before this change are not counted. When the
   check cannot run (no network, no audit tool), treat it the same way: say
   the check did not run, and ask.

## Workflow

### 1. Name the need

One sentence: which capability, for which call site. *A debounce for the search
input* is a need, and *lodash* is one possible answer to it. When the request
names a package, the need is still what gets evaluated.

### 2. Climb the ladder

- **This codebase.** Search for the capability, not the package name. A
  `retry()` in `src/lib/` is a reason not to add a retry library.
- **Standard library or platform.** `fetch`, `AbortController`, `Intl`,
  `structuredClone`, `crypto.randomUUID`, `URL`, `node:test`; `pathlib`,
  `dataclasses`, `zoneinfo`, `tomllib`. Check the runtime version the project
  actually runs (`engines`, `.nvmrc`, `python_requires`, the CI matrix).
- **An installed dependency.** `date-fns` present and the request says
  `moment`. `zod` present and the request says `joi`.
- **A few lines.** When the need is small and well understood (debounce,
  chunk, clamp, a slug), code beats a dependency.

The first rung that holds ends the evaluation: `USE EXISTING`, or a small
implementation.

### 3. Identify the package

Resolve the exact name in the project's registry and read what comes back —
`references/ecosystem-commands.md` has the read-only command for each
ecosystem. Then check identity: a near-miss of a popular name, a scope the
project does not use, a name that also exists on a private registry the project
uses (dependency confusion), or a repository URL that does not match the claimed
project. `references/identity-checks.md` covers each.

With no network, identity is `UNVERIFIED`. The decision is then at most
`ADD WITH CONDITIONS`, and the condition is to confirm the name resolves to the
expected repository before installing.

### 4. Measure what comes with it

- **Install surface:** lifecycle scripts, native addons, downloads during
  install.
- **Transitive growth:** the dry-run or lockfile count, with the command that
  produced it.
- **Where it lands:** runtime or dev; bundle size only when the project has a
  way to measure it, and never estimated.
- **License:** from package metadata, set against the project's own license
  and how it ships. A combination that might not fit is a question for a human,
  never legal advice.

### 5. Check advisories, then read health

**Advisories come first, and before any install** (rule 9). Query the exact
version that would resolve, then audit a lockfile-only resolution in a
throwaway copy so transitive packages are covered. Subtract what the project's
current audit already reports. Anything left is `ASK BEFORE INSTALL`.

For health, look at the last release, deprecation notices, an archived
repository, the number of maintainers, and a major line the ecosystem has moved
past. Each is a signal with a source, not a score. *Last
published in 2019* is a fact. *Abandoned* is an inference, and it is labeled as
one.

### 6. Decide

| Decision | When |
| --- | --- |
| **USE EXISTING** | A rung below "new dependency" holds |
| **ADD** | The need is real, identity verified, the install surface clean or justified, and health acceptable |
| **ADD WITH CONDITIONS** | Acceptable once stated conditions are met: pin the version, allow its install script explicitly, confirm identity, keep it a dev dependency, vendor it |
| **DON'T ADD** | The name is unresolved or suspicious; the install surface isn't justified by the need; the license conflicts; or a smaller existing option clearly wins |
| **ASK BEFORE INSTALL** | A known advisory affects the resolved version or a package it adds, or the advisory check could not run. The install waits for an explicit yes (rule 9) |

`ASK BEFORE INSTALL` overrides `ADD` and `ADD WITH CONDITIONS`. When a patched
version is itself free of advisories, offer it as the alternative:
`ADD WITH CONDITIONS · pin >= <patched>`.

```
DEPENDENCY  lodash@4.17.15 — debounce for the customer search box
DECISION    ASK BEFORE INSTALL
ADVISORIES  high · GHSA-35jh-r3h4-6jhm · Command Injection · <4.17.21
            high · GHSA-p6mc-m468-83gw · Prototype Pollution · >=3.7.0 <4.17.19
PATCHED     4.17.21 (no advisories)
ASK         Install 4.17.15 anyway, use 4.17.21, or skip?
```

```
DEPENDENCY  <name@range> — <the need>
DECISION    ADD WITH CONDITIONS
WHY         <one or two lines of the evidence that decided it>
CONDITIONS  <pin · allow-scripts · confirm identity · …>
UNVERIFIED  <what could not be checked in this environment>
```

### 7. After the install, read the diff

The install is the requested work. Afterwards, check the manifest and lockfile
diff:

- only the intended package added at the top level
- the transitive count as measured
- range style consistent with the rest of the manifest
- every `resolved` URL on the expected registry host
- integrity hashes present

Report it in one line: `lockfile: +1 direct, +0 transitive, all from
registry.npmjs.org, integrity present`.

## Major upgrades

A major upgrade is a change to every call site. Read the migration guide or
changelog for each major version crossed, from the project's own repository or
documentation. Then grep for the APIs it removes or changes, and list only the
breaking changes this codebase actually hits. Check peer dependencies and
runtime floors against what the project runs. When the call-site list is
non-trivial, report its caller-impact scope through the existing owner:

```
Caller-impact follow-up: express 4 -> 5 changes the verified selected call sites; use the existing project review/implementation owner, not a new sibling installation.
```

## What this skill is not

- **Not a vulnerability scanner.** It checks advisories only for what is about
  to arrive, not for the tree already installed. A known advisory stops that
  install until the developer answers. It does not scan for anything beyond
  what the ecosystem's advisory database reports.
- **Not a license lawyer.** It reports license facts and flags combinations
  that need a person.
- **Not a supply-chain audit.** Standards Compass assesses dependency management
  and supply-chain integrity for the whole project. This skill decides one
  dependency at a time, at the moment it arrives.

## References

- `references/ecosystem-commands.md` — read-only commands per ecosystem: metadata, dry run, audit, install scripts
- `references/identity-checks.md` — unresolved and invented names, typosquats, dependency confusion, repository mismatch

## Worked examples

`examples/use-existing.md` — lodash for one debounce ·
`examples/unresolved-name.md` — a suggested package that does not resolve ·
`examples/major-upgrade.md` — Express 4 to 5, measured against the call sites ·
`examples/patch-bump.md` — the bump that gets no commentary at all.
