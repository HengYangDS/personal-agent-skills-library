---
name: skill-stack-doctor
description: Use when auditing installed agent Skills for source fidelity, format, task behavior, or actual consumer visibility.
---

# Skill Stack Doctor

Audit the real consumer, not a remembered profile map or static grade.

## Workflow

1. Resolve each host, agent, active Skill root, installation owner, links, and managed views. Count physical packages once; do not require Codex user Skills to equal an IDE's bundled view.
   For an active root, enumerate immediate child names and test `(child / "SKILL.md").is_file()` so directory symlinks are included. Report active names, managed links, and physical directories separately. Plain `find` does not descend symlinked Skill directories and can undercount short entrypoints.
   For Skills Manager, derive the canonical physical library from a real managed package link and verify native `repo status`, `agents list` and `skills list --json` at that root. The CLI default or a symlinked root can select another state namespace; do not repair it through database edits. Native `deployed_to` counts explicit targets only. Compare each exact ID/source/selection with its real link and preserve current native export/reference/hook exceptions. Metadata, a directory existing or a root inventory is not loaded/runtime-task proof.
2. Read the entire source package, UI metadata, references, helper callers, license/declaration and native settings. A short entry can link a full procedure and a same-name hit may solve a different task. Run an existing reference validator for format and record its version/command; check actual link scope and helper effects separately. No validator/evaluator installation solely for a green score.
3. Establish publisher commit and package manifest or a captured local source. Record byte-level changes, unresolved provenance, and rollback before proposing restoration.
4. Restore complete role-matched publisher content after full source/reference/notice/native-read/rollback checks; do not require model superiority to repair missing content. For a new workflow, run its relevant task and positive/negative controls. Reserve matched model comparisons for claimed model advantage or reliable triggering. A failed test that did not invoke the Skill cannot attribute harm or benefit to it. Treat `plugin-eval` grades and token scores as diagnostics, not admission gates.
5. Use the existing original Skills Manager as this workstation's default source/deployment owner. Preserve IDs and task-selected consumers; preview exact native deploy/undeploy/export effects and verify complete update/withdraw/restore/rollback in an owned fixture before promotion. Do not reimport an in-place rollback or weaken its removal guard: remove only hash/mode-verified candidate additions, then same-ID update. SkillsGate write operations remain held at their current native PoC/official-release boundary; an available UI or CLI alone does not qualify them, and the discontinued TUI is not a fallback.

## Tool boundary

A retired local Python checker and an obsolete IDE profile are not current health gates. Use actual consumer roots and the native tools above; do not reconstruct retired state to make a historical parity score pass.

Report facts, evidence, unverified limits, and next action. Format alone does not prove source fidelity, task benefit, or UI loading. Keep useful capabilities unless duplicate behavior, broken routing, or safety and privacy risk is demonstrated.

## Effective entry and diagnostic boundaries

Inventory compatibility/shared roots and native plugins as distinct consumers, not additional Manager deployment pairs. For one source reachable at several paths, count physical package, explicit link and effective catalog entry separately. Preserve native service/plugin Skill owners and their versioned sources rather than copying them into a parallel library. Record each foreign or newly arrived entry's exact path, source HEAD/package hash, effect risk and observed reader scope; a changing foreign repository does not grant cleanup authority.

Resolve available diagnostics through native installation owners, including non-PATH shipped launchers. A PATH miss is not missing software. Optional `plugin-eval` start/analyze/compare and reference format checks are source diagnostics; benchmark/metric-pack/model execution has separate effects and budget. Do not shorten sources, invent authorship, amend intended contracts or manufacture native triggering to make a score pass. New scripts/frameworks are not an audit result; prefer the original native commands and retain only bounded exact test evidence.

Report complete fixed-source inclusion, discovery, explicit file read, a real task outcome, natural triggering and running-UI acceptance separately. A positive diagnostic metadata response proves its configured route, not memory storage/model health. Credentials, original sessions, live models, foreign services and user foreground remain outside Skill housekeeping unless the exact owning task authorizes their effect.

## Deployment is a consumer transaction

Treat a Manager deployment change and its consumer-native reference/policy reconciliation as one operation. A correct link is not sufficient: verify that the actual reader can discover and read the complete selected package, then that withdrawal makes the same entry unavailable and restoration returns the same files. Preserve native plugins, stricter permissions, disabled choices and foreign roots. Reconcile from the current exact Manager IDs and target links, never from a copied count or the entire library.

For Hermes, `skills.external_dirs` can point to profile-relative `skills/<selected-name>` entries. Its Dashboard reader skips child directory links, while its CLI and external-root resolver follow them. Direct central-package references bypass link withdrawal. The resolver also caches resolved paths until configuration identity changes, so removing a Manager link alone is not immediate refusal. After each Hermes deploy/undeploy, use the original `hermes_cli.config.atomic_config_write` with the complete readable destination state: reconcile exactly the remaining selected relative paths plus preserved native extras, remove only previously managed deselected references, and keep all unrelated bytes, comments, settings, mode and ownership. Refuse ambiguity, foreign references or concurrent changes instead of guessing. Preview, rehearse exact rollback and verify the original CLI lookup and Dashboard GET both refuse a withdrawn package before calling the transaction complete. Do not patch the reader, edit the database, add a whole-library root, clear a live cache through a test hook, restart a user session or invent a synchronizer.

The original Manager does not perform this Hermes reference transaction automatically. A fresh native configuration write proved immediate reader refusal/restoration without test cache resets; a running App or historical conversation still requires its own acceptance. Keep these limits visible rather than claiming automatic integration or future-install reliability from this repair.

## Native task preflight reference

Use only the current client's original configuration, tools and source paths. A failed caller assertion is not a native product failure.

- For OpenCode, `debug scrap` returns stored project records, not a fresh verdict for the current working directory. Resolve the actual read pattern through a successful original `debug agent ... --tool read` result and its exported session `path.cwd` / `path.root`; do not create history, reset caches or commit dummy code merely to change the listing.
- Keep the exact native cwd, HOME/global discovery, selected Agent and merged permission map identical for required-read/refusal preflight and inference. A read allow does not replace an external-directory allow for an input outside cwd; preserve last-match rule order in both global and Agent layers. Verify the full input and forbidden controls at the actual invocation location through the original native tools. A passing directory-local debug call does not qualify a later HOME-based run. Keep this correction invocation-only; do not widen live policy, preload a Skill or reopen a closed task after an unrelated state change.
- Native permissions are ordered after deep configuration merges. A wildcard deny placed after specific read/Skill allows can disable them. Inspect the original `debug agent` rules and tool map before inference; preserve the exact live `permission.skill` and use explicit process-only denials for other tools. Its `invalid` tool is the original non-effectful error stub, not a new capability. Model work must not start until required complete reads and forbidden-read/write controls pass.
- A native SkillTool can return an alias directory as its reference base. A canonical central-path grant does not necessarily authorize that alias before filesystem resolution. Bind exact read selectors and external-directory grants to the actual enabled catalog location plus its verified canonical source, only for already selected/allowed packages. Keep those grants invocation-only; never expose all roots or weaken live policy.
- Classify errors from original error events, tool status and process outcomes, not words such as `authentication`, `401` or `403` embedded in source text or a successful answer. A caller timeout with no native auth error is a timeout, not an authentication hold. Preserve closed attempts; an unattempted independent control remains within its original budget, not a retry or authority for another model.
- Keep actual user HOME and native Skill/config discovery separate from caller-owned XDG session/cache state where the original client supports that split. Do not copy credentials or user sessions. Complete current-source discovery, native tool callability, natural entry selection, an unfinished task and a correct completed task are distinct outcomes; report exact token/latency records and unknown in-flight usage rather than infer zero cost or general reliability.
