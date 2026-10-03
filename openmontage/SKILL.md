---
name: openmontage
description: Create, edit, or inspect video productions through the installed OpenMontage pipelines and local composition tools. Use for OpenMontage, reference-video analysis, explainers, screen demos, or source-footage editing; not its unavailable private Studio service.
---

# OpenMontage

This is a local discovery entry for the official toolkit, not a replacement production framework. The complete upstream instructions and all pipeline resources remain in the installed toolkit.

## Resolve the installed toolkit

Use the current user's home, not a copied username:

```sh
OPENMONTAGE_ROOT="$HOME/.local/share/openmontage/08e2151fa02de28a5d6a312b3d575692bf147ad7"
```

Read `AGENT_GUIDE.md` under that root **in full** before a production request. It owns pipeline selection, provider discovery, stage directors, approvals, checkpoints, review and output delivery. Read `PROJECT_CONTEXT.md` when architecture or file ownership matters. Do not replace these documents with this entry, a generic video skill, or the bundled HeyGen/OpenClaw integration cards.

Run the upstream capability query from the resolved root using its existing Python environment:

```sh
cd "$OPENMONTAGE_ROOT"
PATH="$OPENMONTAGE_ROOT/.venv/bin:$OPENMONTAGE_ROOT/.runtime/hyperframes/node_modules/.bin:$PATH"   ./.venv/bin/python -c 'from tools.tool_registry import registry; import json; registry.discover(); print(json.dumps(registry.provider_menu_summary(), indent=2))'
```

For a vague first brief, read `skills/meta/onboarding.md`. For a reference video, read `skills/meta/video-reference-analyst.md`; source footage is a different workflow. Select and read the actual manifest in `pipeline_defs/`, then the referenced stage director and tool skills as production proceeds. Never call paid APIs or generate assets first and infer a pipeline afterward.

## Native local entry points

The existing global Mise configuration provides these commands from any working directory:

- `mise run openmontage:catalog` lists bundled free demos.
- `mise run openmontage:board` serves Backlot on `127.0.0.1:4750` in the foreground; use an owned process handle and stop only that process when finished.
- `mise run openmontage:studio` opens the local Remotion composition editor. This is **not** the private OpenMontage Studio product.
- `mise run openmontage:demo` renders the disposable setup demo under `$HOME/Movies/OpenMontage/setup-demo/renders/`; do not use it to overwrite user footage or another production.

## Existing local boundaries

Projects and outputs default to `$HOME/Movies/OpenMontage`. An explicit user-selected project directory takes precedence; bind the selected directory as the project root, its containing directory as the parent, and the derived output root through native project initialization. If initialization cannot represent that choice, retain its exact gap without relocating the project. Do not edit the pinned official toolkit source or install another copy. Host settings live in `$HOME/.config/openmontage/config.yaml`. Read current configuration instead of assuming a historical budget or provider count. Preserve the selected budget, credential owner and native approval gates. Explicit full-run user authorization persists across stages; record it through the native decision contract where supported. A schema mismatch is recorded in an existing native rationale/notes field or the project's existing evidence owner. Never fabricate approval or ask repeated permission questions for already-authorized work; creative quality review remains separate from user authorization. Provider configuration still needs its own explicit scope.

Report actual capability availability. For a composition stage, Remotion and HyperFrames are distinct render choices: when both are available, present their task-specific tradeoffs and select under existing user authorization; this does not require another question when full-run selection was authorized. A simple footage trim does not need this comparison. Voice-dataset licensing and listening quality require separate current evidence; synthesis or file existence proves neither.

Backlot is an observer, not an acceptance gate. A demo render without checkpoints is a renderer smoke test, not full pipeline completion. Do not add background services, automatic ingestion, model routing changes or permanent model loading as a side effect of a video request.

## Qualify the requested film

For a custom technical short, derive picture identity and movement from the reviewed topic before choosing assets or a preset. Use actual source diagrams and compositions where they carry the argument. Asset availability is not art direction. A static frame or clean geometry cannot prove video language, intelligibility, timing or artistic taste; review a complete short audiovisual sample before extending it. After two rejected artistic refinements, reconsider the composition premise rather than tuning the same board.

Treat the registry as toolkit scope. Using an already-authorized native service is distinct from persisting provider configuration. Inventory available host models and services separately through metadata and task-specific bounded calls; do not import keys or change routing merely because the registry reports no cloud providers. Useful same-input runtime or model trials justify adoption; labels, package counts and file existence do not.

Bind voice identity, supported control, selected waveform and actual alignment separately. A text direction unsupported by a TTS model is not applied performance control. Preserve protected voiced samples and phrase tails; punctuation must come from exact text when the aligner omits it. Match audio start, fps, duration, fonts and semantic event inputs before describing runtime outputs as a controlled comparison.

Keep the repository's existing task/Change ledger as progress owner; for a project without one, use its native pipeline checkpoints. Native OpenMontage artifacts are validated projections of its stages, not a second task ledger. When a source/schema cannot represent the chosen runtime or approved scope, retain the exact interoperability gap and use the existing production owner without inventing a completed pipeline. Preserve canonical toolkit sources and successful evidence.
