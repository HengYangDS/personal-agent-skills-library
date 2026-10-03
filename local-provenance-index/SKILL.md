---
name: local-provenance-index
description: Use when local outputs or status claims need source and command traceability.
---

# Local Provenance Index

Trace a delivered local artifact or status claim to the exact source and operation that produced it. This package retains the complete MIT [run-provenance procedure](references/run-provenance/run-provenance.md) and unchanged stdlib helper from `e-eight/scicomp-skills` at `2401c9f165320fb0c1fdd879b3fb63e264f138d5`. No stable release was observed. This is a documented same-task forward adaptation, not proof of the former card's ancestry.

## Select the evidence boundary

- For an existing output, read its complete manifest, input/output identities and original run receipt. Compare them with the actual delivered file and exact consumer path. A nearby script, matching basename or old successful command does not establish that it produced those bytes.
- For a new computational run, read the complete publisher procedure and [helper](references/run-provenance/scripts/manifest.py). Use the existing project/runtime and an explicitly approved new run directory; do not add an experiment-tracking service or another controller.
- For a status-only claim, cite the authoritative command, selected host/container, timestamp, result and supporting artifact. A metadata inventory is not runtime acceptance. Keep source facts, observations and interpretation distinct.

## Existing-artifact investigation

1. Identify the actual delivered file, its owner and the claim being checked. Resolve its absolute path and any literal link without following unrelated trees. Do not inspect secrets, account stores or private sessions to build an inventory.
2. Trace raw inputs, resolved parameters, code revision and dirty state, named RNG streams, runtime/dependency versions and the original execution record. Record only task-relevant nonsecret values. Unknown input, code or execution identity remains unknown.
3. Reconcile each input and output path, content hash, byte count and relevant mode with the recorded receipt. Hash only approved nonsecret artifact files, never credentials or secret-bearing configuration/diffs. An overwritten output or changed input breaks reproducibility until the discrepancy is explained.
4. Check completion separately from provenance: exit code, terminal process, partial outputs, verifier result and actual target/consumer. A manifest marked `complete` is not an independent proof that the data or conclusion is correct.
5. Report the verified chain and exact gaps. Keep sample, synthetic, fallback, stale and unverified classes explicit; do not manufacture a receipt retrospectively or relabel a copy as an independently reproduced run.

## New-run recording

Write the manifest before computation with `running`, then finalize status, timing, exit code and output hashes on success or failure. Preserve raw inputs; derived results belong in a separate owned directory. The publisher's helper is stdlib-only:

```python
from manifest import RunManifest

with RunManifest(run_dir, params=resolved_public_params, seeds=seeds,
                 inputs=approved_inputs, repo=repo, require_clean=True) as receipt:
    artifact = run_requested_task()
    receipt.add_output(artifact)
```

Resolve the helper/module and project Python from their actual owners; this example is not a requirement to copy code into every repository. Establish an outer execution deadline and exact owned-process cleanup when the operation needs it.

## Original-helper limitations

- `require_clean=True` rejects a dirty Git tree, but a non-Git directory produces `available: false`, not refusal. If revision identity is required, check it before starting. The default is `False`; do not infer a clean-run gate from using the class.
- Dirty-diff capture can include sensitive content. Use the helper only after the exact requested public repository/input/parameter scope is qualified. Otherwise retain nonsecret metadata and mark the missing code preimage; do not read secrets and filter afterward.
- Reusing an output directory can replace its manifest. Require a new or explicitly approved empty run directory. Do not pass `extra` keys that override the original status, identity, inputs or outputs.
- Inputs are hashed at construction; registered outputs are hashed at finalization. Verify that inputs did not change during execution and inspect missing output markers. Exception text/tracebacks can contain private data and are not automatically publishable.
- `write_figure_provenance` records run basenames and a script revision, not the figure's content hash or complete run paths. Reconcile the actual figure and full run manifests before claiming reproducibility.

## Deliver

Use an existing project evidence owner, or a small adjacent Markdown/JSON manifest when none exists. Include artifact, source/run identity, command, observed time, owner, verification result, explicit uncertainty and next action. Read approved changed records back. Preserve immutable evidence; remove only exact proved disposable outputs after holder checks. No database or scheduled provenance sweep is introduced.
