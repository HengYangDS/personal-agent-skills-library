# <Factor Experiment>

Date: <YYYY-MM-DD>
Owner: <owner>
Experiment id: <id>

## Hypothesis

<What should predict what, over what horizon, and why.>

## Experiment Boundary

| Field | Value |
|---|---|
| Universe | <symbols/assets/selection rule> |
| Date range | <start to end> |
| Frequency | <frequency> |
| Forward horizon | <horizon> |
| Data source | <public/manual/provider/synthetic/fallback> |
| Fallback flag | <true|false> |
| Baseline | <baseline factor/model> |

## Feature Construction

| Feature | Inputs | Timing rule | Leakage check |
|---|---|---|---|
| <feature> | <inputs> | <as-of rule> | <passed|failed|not checked> |

## Evaluation

| Metric | Value | Baseline | Sample | Stability |
|---|---:|---:|---:|---|
| IC | <value> | <value> | <n> | <notes> |
| Rank IC | <value> | <value> | <n> | <notes> |
| Hit rate | <value> | <value> | <n> | <notes> |
| Turnover | <value> | <value> | <n> | <notes> |

## Diagnostics

- Regime stability: <notes>
- Sector/asset concentration: <notes>
- Outlier sensitivity: <notes>
- Transaction cost sensitivity: <notes>
- Multiple testing risk: <notes>

## Decision

<admit|rerun|needs_data|needs_lineage|reject> — <reason>

## Known Limits

- <What remains unproven>

## Next Actions

- <owner>: <next experiment, robustness check, or data repair> by <date or trigger>
