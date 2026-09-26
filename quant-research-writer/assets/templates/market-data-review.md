# <Market Data Review>

Date: <YYYY-MM-DD>
Owner: <owner>
Dataset: `<path|vendor|table>`

## Review Result

<pass|fail|needs_lineage|sample_only|fallback_only> — <reason>

## Requested Coverage

| Field | Requested | Observed |
|---|---|---|
| Symbols | <symbols> | <symbols> |
| Date range | <start to end> | <start to end> |
| Frequency | <frequency> | <frequency> |
| Fields | <OHLCV/features> | <columns> |

## Source and Lineage

- Source class: <public/manual/provider/synthetic/fallback>
- Vendor/file: `<path|vendor>`
- Run id: <run_id>
- Fallback: <true|false>
- Manifest: `<path>`
- Contract command: `<command>`

## Contract Checks

| Check | Status | Evidence | Notes |
|---|---|---|---|
| Schema | <pass|fail> | `<path|command>` | <notes> |
| Date sorting | <pass|fail> | `<path|command>` | <notes> |
| Duplicate keys | <pass|fail> | `<path|command>` | <notes> |
| Missing values | <pass|fail> | `<path|command>` | <notes> |
| Price/volume validity | <pass|fail> | `<path|command>` | <notes> |

## Research Impact

- Allowed use: <workflow validation, exploratory research, benchmark, production input>
- Blocked use: <investment claim, strategy promotion, live trading, etc.>

## Known Limits

- <Data gap, vendor issue, sample limitation, fallback boundary>

## Next Actions

- <owner>: <repair, refresh, vendor check, lineage update, or contract rerun> by <date or trigger>
