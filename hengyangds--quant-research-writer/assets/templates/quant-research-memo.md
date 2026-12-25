# <Quant Research Question>

Date: <YYYY-MM-DD>
Owner: <owner>
Promotion state: <workflow_validation|research_hypothesis|paper_candidate|production_candidate|reject>

## Answer

<Conclusion, confidence, and allowed interpretation.>

## Hypothesis

- Research hypothesis: <hypothesis>
- Null/baseline: <baseline>
- Decision/action required: <admit, rerun, reject, collect more data, paper trade>

## Data Boundary

| Field | Value |
|---|---|
| Universe | <symbols/assets/selection rule> |
| Date range | <start to end> |
| Frequency | <daily/intraday/tick/other> |
| Source | <public/manual/provider/synthetic/fallback> |
| Vendor or file | `<path|vendor|dataset>` |
| Fallback flag | <true|false> |
| Lineage manifest | `<path>` |
| Contract check | `<command or artifact>` |

## Feature and Label Definition

| Item | Definition | Leakage check | Notes |
|---|---|---|---|
| <feature/label> | <definition> | <passed|failed|not checked> | <notes> |

## Evidence

| Layer | Artifact | What it proves | Limit |
|---|---|---|---|
| Raw data | `<path>` | <claim> | <limit> |
| Cleaned data | `<path>` | <claim> | <limit> |
| Features | `<path>` | <claim> | <limit> |
| Metrics | `<path>` | <claim> | <limit> |

## Results

| Metric | Value | Baseline | Sample | Notes |
|---|---:|---:|---:|---|
| <IC/return/Sharpe/drawdown/turnover> | <value> | <value> | <n> | <costs/slippage/risk> |

## Risk and Failure Modes

- Data quality: <missing values, survivorship, vendor issues>
- Method: <overfit, leakage, unstable regime>
- Portfolio/risk: <concentration, turnover, capacity, drawdown>
- Execution: <cost, slippage, borrow, latency>

## Known Limits

- <What this memo does not prove>

## Next Actions

- <owner>: <next data check, experiment, review, or promotion gate> by <date or trigger>
