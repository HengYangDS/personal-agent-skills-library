---
name: manual-csv-lane
description: Use when a user manually downloads CSV data for local import, validation, normalization, or analysis without provider login.
---

# Manual CSV Lane — Complete Native File Conversion

Full host integration of the official `duckdb/duckdb-skills` `convert-file` procedure at fixed `7feda8e01e22bc0886c86123f3884947e36d8c69`, with its MIT notice. The [complete publisher entry](references/upstream-convert-file.md) remains verbatim; its full body is also below. This is a task-fit forward integration, not proof that the earlier local CSV card originated with DuckDB. The fixed official main has no established tagged stable release.

## Source and conversion contract

A user-downloaded CSV is a legitimate data source, not automatically synthetic or trustworthy. Preserve its exact raw bytes, source/download/as-of metadata, terms, symbol meaning, time range and adjustment status. Do not infer a license, split adjustment or exchange calendar from a filename or a 50-to-25 price change. Record unknown values rather than manufacturing evidence or refusing a useful local import solely because the original website needs login.

Resolve the exact source and requested destination parent/file. Multiple basename matches are ambiguity, not permission to take the first `find` result. List the selected transformation and complete preimage before writing; refuse an unrequested overwrite. A format conversion can change types, nulls, ordering or metadata even when row counts match. Inspect the actual reader options and consumer schema, not just the output extension.

For lexical CSV fidelity, use an explicit schema or `read_csv(..., all_varchar=true, nullstr='')` when empty cells are the declared missing token. Keep leading-zero identifiers and literal `NA` distinct from absent values; declared date/unit/currency conventions govern later typed conversion. All-VARCHAR is not the final business schema. Default automatic inference in the publisher examples is optional and must not silently rewrite meaning. Keep raw and parsed/invalid-status fields separate where coercion would hide bad values.

Use the existing repository/native DuckDB owner and compatible fixed runtime; do not install another engine, cloud client or extension because an example says to retry. For local CSV/Parquet, use `:memory:`, `-no-init`, an exact allowlist, disabled automatic extension loading/installation, no persistent secrets and locked external access. Read [native lossless conversion](references/native-csv-conversion.md) when a concrete format conversion is needed. Do not initialize or execute a `.duckdb-skills/state.sql` that can contain secrets, or read all agent sessions; those are separate native owners.

Publisher `$0`, `$1` and slash-command references describe its Claude plugin interface, not shell expansion or Codex/MCP permission. Resolve real user-selected inputs explicitly. Source tools/metadata and implicit discovery remain advisory under the current Agent policy. Remote S3/GCS/Azure credentials, `CREATE SECRET`, new output formats/extensions, partitioning and compression need their exact consumer authorization and installation owner; this local workflow does not acquire them or weaken security after a failure.

After writing the selected output, re-read it. Compare schema, every transformed value and multiplicity, keys, row counts and declared order; preserve raw hashes and reconcile the requested manifest/report. `EXCEPT ALL` in both directions checks multiset equality, not ordering. Binary Parquet bytes need not equal CSV bytes: preserve exact source/output hashes separately and prove logical fidelity. For market research, route to the selected market contract and quant admission owner before a market interpretation; successful file conversion is not an investment conclusion.

## Retained original manual import workflow

# Manual CSV Lane

Manual CSV import is a legitimate low-friction path when APIs are rate-limited or account-bound.

## Workflow

1. Keep the original CSV immutable or copy it into a raw data folder.
2. Record source page, download time, symbols, date range, and user-provided context.
3. Normalize into the expected schema and run contract checks.
4. Write a manifest linking raw file, normalized file, and report.

Do not infer licensing, adjustment policy, or symbol semantics when the CSV does not state them.

## Complete publisher convert-file procedure

You are helping the user convert a data file from one format to another using DuckDB.

Input file: `$0`
Output file: `${1:-}`

## Step 1 — Resolve input and output

**Input**: `$0`. If it's a bare filename (no `/`), resolve to a full path with `find "$PWD" -name "$0" -not -path '*/.git/*' 2>/dev/null | head -1`.

**Output**: If `$1` is provided, use it as the output path. If not, default to the same stem as the input with a `.parquet` extension (e.g., `data.csv` → `data.parquet`).

Infer the output format from the output file extension:

| Extension | Format clause |
|---|---|
| `.parquet`, `.pq` | *(default, no clause needed)* |
| `.csv` | `(FORMAT csv, HEADER)` |
| `.tsv` | `(FORMAT csv, HEADER, DELIMITER '\t')` |
| `.json` | `(FORMAT json, ARRAY true)` |
| `.jsonl`, `.ndjson` | `(FORMAT json, ARRAY false)` |
| `.xlsx` | `(FORMAT xlsx)` — requires `INSTALL excel; LOAD excel;` |
| `.geojson` | `(FORMAT GDAL, DRIVER 'GeoJSON')` — requires `LOAD spatial;` |
| `.gpkg` | `(FORMAT GDAL, DRIVER 'GPKG')` — requires `LOAD spatial;` |
| `.shp` | `(FORMAT GDAL, DRIVER 'ESRI Shapefile')` — requires `LOAD spatial;` |

## Step 2 — Convert

Run a single DuckDB command. Prepend extension loads as needed based on both the input and output formats.

```bash
duckdb -c "
<EXTENSION_LOADS>
COPY (FROM '<INPUT_PATH>') TO '<OUTPUT_PATH>' <FORMAT_CLAUSE>;
"
```

For remote inputs (`s3://`, `https://`, etc.), prepend the same protocol setup as `read-file`:

| Protocol | Prepend |
|---|---|
| `s3://` | `LOAD httpfs; CREATE SECRET (TYPE S3, PROVIDER credential_chain);` |
| `gs://` / `gcs://` | `LOAD httpfs; CREATE SECRET (TYPE GCS, PROVIDER credential_chain);` |
| `https://` / `http://` | `LOAD httpfs;` |

**If the user mentions partitioning** (e.g., "partition by year"), add `PARTITION_BY (col)` to the format clause. This only works with Parquet and CSV output.

**If the user mentions compression** (e.g., "use zstd"), add `CODEC 'zstd'` for Parquet output.

## Step 3 — Report

On success, report:
- Input file and detected format
- Output file, format, and size (`ls -lh`)
- Row count if quick to compute

On failure:
- **`duckdb: command not found`** → delegate to `/duckdb-skills:install-duckdb`
- **Missing extension** → install it and retry
- **Input parse error** → suggest the user check the input format or try `/duckdb-skills:read-file` first to inspect it
