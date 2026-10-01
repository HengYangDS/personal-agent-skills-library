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

Projects and outputs belong under `$HOME/Movies/OpenMontage`; do not edit the pinned official source or install another copy. Host settings live in `$HOME/.config/openmontage/config.yaml`. The configured paid budget is zero and no provider key has been imported. Preserve that budget and the toolkit's native approval gates; paid-provider configuration needs separate explicit authorization.

Report actual capability availability. Remotion and HyperFrames are distinct render choices: when both are available, present both with their tradeoffs before selecting a production runtime. Local Piper narration has been generated, but the installed voice datasets' commercial-license status is not established; do not claim commercial clearance or audible quality from file existence.

Backlot is an observer, not an acceptance gate. A demo render without checkpoints is a renderer smoke test, not full pipeline completion. Do not add background services, automatic ingestion, model routing changes or permanent model loading as a side effect of a video request.
