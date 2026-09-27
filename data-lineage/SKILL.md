---
name: data-lineage
description: Use when tracing datasets, ETL paths, transformations, provenance, freshness, or downstream consumers.
---

# Data Lineage

Trace data from origin to consumer before changing it.

## Workflow

1. Identify source, extraction, transform, storage, serving, and consumer layers.
2. Record schema, keys, freshness, ownership, and quality checks at each boundary.
3. Distinguish raw data, derived data, caches, and reports.
4. Verify changes against downstream expectations.
5. Document unresolved gaps as lineage risks.
