# Native lossless CSV and Parquet conversion

Use the currently installed DuckDB or the task's locked runtime; discover its executable identity before running. These examples show declared local CSV/Parquet operations, not installation instructions. Replace input/output placeholders with the exact already resolved paths and escape SQL string literals; do not select an arbitrary matching basename or expand a remote URL automatically.

## Read with explicit lexical/null policy

```sql
SET allowed_paths = ['INPUT.csv'];
SET autoinstall_known_extensions = false;
SET autoload_known_extensions = false;
SET allow_persistent_secrets = false;
SET enable_external_access = false;
SET lock_configuration = true;

SELECT * FROM read_csv('INPUT.csv', header=true, all_varchar=true, nullstr='') LIMIT 20;
```

Use `duckdb -no-init -batch -bail -json :memory: -f <owned-query.sql>` with a caller deadline and closed stdin. A file-reading allowlist is not a read-only output policy: separately enumerate authorized write targets and use the execution environment's write boundary. Do not log private rows by default; select bounded aggregate/status diagnostics when row data is sensitive.

## Convert only the requested output

If the exact output is absent or its full preimage and replacement are authorized, add that precise output file to the allowlist before locking configuration:

```sql
COPY (
    SELECT * FROM read_csv('INPUT.csv', header=true, all_varchar=true, nullstr='')
) TO 'OUTPUT.parquet' (FORMAT parquet);
```

This deliberately preserves CSV lexical values as VARCHAR. When a typed schema is required, declare it from the actual consumer and keep invalid/ambiguous values observable. Parquet or CSV conversion is not permission to mutate an existing database, discover credentials or install Excel/spatial/httpfs extensions. An installed tool can still be unable to parse a requested format; report the exact boundary rather than automatically installing a sibling.

## Verify the complete conversion

Re-read both selected files under the same declared schema/null policy. Bidirectional `EXCEPT ALL` returning no rows establishes complete cell/multiplicity parity; test row order separately if it is contractual. Verify original raw hash, output hash, all input/output columns, symbols, dates, missingness statuses, counts and explicit transformations. A zero error exit, same row count or sample of twenty rows is insufficient. Keep one requested report and the existing artifact manifest; no new management database or scheduler.

This native technique has been exercised on synthetic lexical CSV/Parquet and the existing project's documented example data. Those checks do not classify an unexamined real file, prove upstream licensing/adjustments or authorize a trading claim.
