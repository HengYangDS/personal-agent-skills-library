# Native market contract queries

Choose the existing repository quality runner first when its scope matches the promised contract. Otherwise the original installed DuckDB can perform finite CSV/Parquet file checks without a new service or framework. Resolve the input and manifest as current source, not an example path.

## Bound native execution

Use `duckdb -no-init -batch -bail -json :memory: -f <owned-query.sql>`, closed stdin, a caller deadline, OS read-only scope and exact `allowed_paths`. Before locking, set `autoinstall_known_extensions=false`, `autoload_known_extensions=false`, `allow_persistent_secrets=false`, `enable_external_access=false`, then `lock_configuration=true`. Keep the active user's native config/state/credentials outside the check. Native allowed paths identify files, not secret authorization or a write denial.

## Preserve raw values and parsing errors

Use `read_csv(..., header=true, all_varchar=true, nullstr='')` only under a declared empty-null policy. Create separate parsed fields using `try_cast`; explicitly query null/nonfinite typed values while retaining source coordinates. A `NaN`, malformed date, overflow or missing volume must remain a finding, not become a silently dropped row. The consumer decides whether zero/negative prices are valid for the instrument; the original general equity OHLCV rules are not a futures or spread contract.

## Verify full coverage, not extrema

Construct the expected `(symbol, session)` set from the user-requested universe/time interval and official declared calendar plus per-symbol listing/suspension rules. An SQL VALUES grid is acceptable for an explicit fixture, not proof of an exchange calendar. Use anti-joins both directions against DISTINCT delivered keys to report exact missing and unexpected pairs. Independently `GROUP BY symbol, session HAVING count(*) > 1` finds duplicates that DISTINCT would conceal.

Check high/low against open/close, finite required values, volume and type/unit rules. Do not let SQL NULL comparisons or `greatest`/`least` null behavior waive an invalid numeric finding. If no high/low column exists, mark that part inapplicable rather than invent values. Do not normalize or repair the file as part of a read-only check.

## Reconcile provenance and time

Before a final `pass`, reconcile complete raw/output hashes, rows/keys, source URL/path, provider, as-of/download time, run identity, fallback, terms and raw/adjusted basis with the supplied manifest. Public endpoints and physically executed SQL do not prove provenance, licensing or current price truth. Point-in-time feature joins must use the declared available-at timestamp as well as event time and explicit entity/tolerance/direction constraints. Missing lineage or calendar/adjustment proof keeps `needs_evidence`.

Return `pass`, `fail` or `needs_evidence` with exact selected files, coordinates, executed checks and unverified limits. Further quant admission uses its separate exact labels; synthetic/example rows stay `sample_only`. An existing dbt factor query executed on its documented example seed is a real source exercise, not a live-data or investment conclusion.
