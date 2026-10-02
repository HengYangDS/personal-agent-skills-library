# Native SQL Value Lineage

Use the existing project-qualified SQLGlot runtime; on this workstation the current native uv SQLMesh installation owns SQLGlot. Resolve the native tool/interpreter and inspect `sqlglot.lineage.lineage` before use. Do not hardcode this host's username or install a parallel parser. Preserve repository runtime pins.

The original function takes `schema` for table/column types and `sources` for SQL query expansion. They are not interchangeable. Current `Node` exposes `name`, `expression`, `source` and `downstream`; the publisher's `step.node` example is not this native API.

## Read-only procedure

1. Read the exact SQL/code, bindings and intended consumer. Keep dbt refs, view names, schema and dialect explicit. Expand a template only from established source identity; preserve the original and rendered literals and mark fixture-only schema assumptions.
2. Ask native `lineage(column, sql, schema=..., dialect=..., validate_qualify_columns=True)` for a projected field, or `lineage(None, ...)` for every named output. No database connection is involved in this static call.
3. Inspect every `Node.walk()` value path and its source expressions. Leaf table columns identify value provenance; aggregation, join/filter control dependencies, dynamic SQL/UDF effects and physical execution need separate source/runtime evidence. A static tree is not a proof that the pipeline ran.
4. Check a known mapping plus a missing output and invalid SQL. Do not accept an empty graph, unresolved leaf or approximate parsing as complete trace.
5. Map the verified producer/consumer and freshness/owner gaps in the existing requested carrier. For notifications, writes, instrumentation or diagrams, honor the actual authorized task instead of starting another lineage system.

```python
from sqlglot.lineage import lineage

query = "SELECT close / NULLIF(open, 0) - 1.0 AS ret FROM a_share_daily"
schema = {"a_share_daily": {"open": "DOUBLE", "close": "DOUBLE"}}
node = lineage("ret", query, schema=schema, dialect="duckdb", validate_qualify_columns=True)
for step in node.walk():
    print(step.name, step.expression.sql(dialect="duckdb"))
```

This native route is verified on the actual `di-effect` factor SQL through two CTEs and `SELECT *`: ret derives from both open and close; date/symbol/volume preserve their exact columns. The dbt ref binding and schema in the parser fixture are not observed database metadata. Missing projected columns and invalid SQL are refused. No schema generation, database write or live financial claim follows.

The original OpenLineage/DataHub/Marquez reference files remain complete for tasks that actually need them. Before using their snippets, inspect current official provider schemas and annotation/identifier semantics; example API calls and values are not installation, event-emission or production permission.
