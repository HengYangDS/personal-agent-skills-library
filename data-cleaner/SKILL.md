---
name: data-cleaner
description: Use when cleaning, normalizing, validating, deduplicating, reshaping, or quality-checking CSV, JSON, spreadsheets, logs, or tabular datasets.
---

# Data Cleaner

Clean data with reproducible transformations and explicit quality checks.

## Workflow

1. Inspect schema, sample rows, encodings, nulls, duplicates, ranges, and key fields.
2. Define cleaning rules before transforming.
3. Use structured parsers rather than ad hoc string edits.
4. Write reproducible scripts or notebook cells for nontrivial changes.
5. Report row counts, dropped records, anomalies, and validation results.

## Rules

- Preserve raw input or work on a copy.
- Do not silently coerce ambiguous values.
- Keep personally sensitive data out of logs and examples.
- Validate output against expected schema.
