---
name: manual-csv-lane
description: Use when a user manually downloads CSV data for local import, validation, normalization, or analysis without provider login.
---

# Manual CSV Lane

Manual CSV import is a legitimate low-friction path when APIs are rate-limited or account-bound.

## Workflow

1. Keep the original CSV immutable or copy it into a raw data folder.
2. Record source page, download time, symbols, date range, and user-provided context.
3. Normalize into the expected schema and run contract checks.
4. Write a manifest linking raw file, normalized file, and report.

Do not infer licensing, adjustment policy, or symbol semantics when the CSV does not state them.
