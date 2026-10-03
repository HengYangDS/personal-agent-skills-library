---
name: quant-data-lineage
description: Use when quant features, parquet files, reports, backtests, or research outputs need source, fallback, run, or vendor traceability.
---

# Quant Data Lineage

Trace every reported quant number, feature and dataset to actual input bytes, transformation, run and availability time. This package retains the complete MIT [e-eight run-provenance procedure/helper](references/run-provenance/run-provenance.md) at `2401c9f165320fb0c1fdd879b3fb63e264f138d5` and the complete [j4flmao data-lineage procedure](references/data-lineage/data-lineage.md) with all eight references at `d9f812988c8926767ee96f66c1a340d65b595799`. No stable releases were observed. Original notices are included; historical first authorship of the old card remains unproved.

## Bind the delivered claim

1. Name the exact dataset, feature, report, figure or backtest being delivered, the intended claim and current project owner. Inspect the actual destination/consumer, not only a similar output filename or a source script.
2. Classify inputs as observed public, provider-backed, manual import, synthetic/sample, cached or fallback. Preserve source/vendor, terms/entitlement scope, requested and observed universe, interval, date coverage, venue, currency, units and adjustment convention. Unknown provenance stays unknown.
3. Read the complete run procedure for run-level evidence; use the complete data-lineage references only for needed column/value/dependency or explicitly requested shared-service depth. No OpenLineage event, DataHub/Marquez service, database or graph is required for a local trace.

## Reconstruct the actual chain

- Follow raw input → cleaning/selection → features → experiment/portfolio → report/consumer. Record complete paths, approved nonsecret hashes, byte/row counts, schema, transformation revision and original run ID/receipt at each material edge.
- For column lineage, identify actual source expressions and joins/filters/windows rather than attach every input to every output. [Column-lineage](references/data-lineage/references/column-lineage.md) and [graph-model](references/data-lineage/references/lineage-graph-model.md) describe the full source method. SQL parsing proves source-derived dependencies, not that a job ran or the result is fresh.
- Reconcile the recorded input and output identities against actual delivered bytes. Preserve raw sources; inspect dropped rows, duplicates, missing intervals and any authorized coercion/fill. A script reference or self-consistent manifest does not prove execution.
- Keep direct value lineage separate from universe selection, eligibility, join/filter and row-count dependencies. Downstream impact includes reports, strategies and exported datasets, not just an immediate table.

## Point-in-time and licensed research

Record event time, publication/availability time, revision/vintage and when the run could access each value. Current financial statements, adjusted prices, survivorship-filtered symbols or restated macro history cannot be retroactively claimed available at the historical decision time.

Bind exchange calendar/timezone, corporate actions, delistings, original universe membership and vendor entitlement where the claim depends on them. If these records are absent, mark the relevant edge/claim unverified and name the data needed. Do not invent an as-of time or infer licensing from public reachability.

## Run evidence and native helper

Read the unchanged [RunManifest helper](references/run-provenance/scripts/manifest.py) before use. It records resolved params/seeds, code/dirty diff, nonsecret environment versions, input/output hashes and success/failure. Use only approved public inputs and a new owned run directory with the existing runtime. Its default `require_clean=False`, non-Git `available:false`, dirty-diff/exception privacy, mutable input and output-directory overwrite limitations require explicit preflight; no arbitrary user configuration/session/credential hashing.

For figures, the original helper's basename-only run list is not sufficient: reconcile full run paths, source scripts and actual rendered artifact hash. For a failed job, distinguish intended from observed lineage and partial outputs. Do not backfill a historical successful run receipt from current code.

## Optional shared lineage depth

Read [OpenLineage integration](references/data-lineage/references/openlineage-integration.md), [tools](references/data-lineage/references/lineage-tools.md), [impact analysis](references/data-lineage/references/lineage-impact-analysis.md), [governance](references/data-lineage/references/lineage-governance.md), [automation](references/data-lineage/references/lineage-automation.md) and [visualization](references/data-lineage/references/lineage-visualization.md) only for that requested branch. Publisher snippets contain illustrative APIs, forced service/graph rules and sample thresholds; verify the current official implementation and retain this host's actual project/permission/retention owner before any effect. They are not authority to install, emit, rescrape, notify or schedule.

## Deliver and qualify

Use lineage columns when useful, otherwise a companion manifest with `run_id`, `created_at`, `input_path`, `output_path`, `source`, `fallback`, `symbols`, `date_range`, `rows`, `verifier`, plus the claim-specific identity/availability fields above. Return the verified chain, missing/contradictory edges, downstream consequences and exact next action.

Reports state the input class and evidence limitations. Fallback, incomplete or unverified lineage cannot support a real-market edge or investment conclusion; it may support only a clearly scoped workflow test. A separate quant-admission decision governs promotion and live use. Preserve immutable evidence and remove only exact authorized disposable residue after readback.
