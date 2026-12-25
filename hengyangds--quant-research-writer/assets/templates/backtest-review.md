# <Backtest Review>

Date: <YYYY-MM-DD>
Owner: <owner>
Strategy/experiment id: <id>

## Review Result

<workflow_validation|research_candidate|paper_candidate|reject> — <reason>

## Test Boundary

| Field | Value |
|---|---|
| Universe | <symbols/assets/selection rule> |
| Date range | <start to end> |
| Frequency | <frequency> |
| Data source | <public/manual/provider/synthetic/fallback> |
| Fallback flag | <true|false> |
| Baseline | <benchmark or naive strategy> |
| Costs/slippage | <assumption> |
| Rebalance rule | <rule> |
| Position/risk limits | <limits> |

## Evidence

| Artifact | Path | What it proves |
|---|---|---|
| Lineage manifest | `<path>` | <source and fallback boundary> |
| Contract report | `<path>` | <data validity> |
| Backtest output | `<path>` | <performance calculation> |
| Risk report | `<path>` | <exposure and drawdown> |

## Metrics

| Metric | Value | Baseline | Limit |
|---|---:|---:|---|
| CAGR/return | <value> | <value> | <limit> |
| Sharpe | <value> | <value> | <limit> |
| Max drawdown | <value> | <value> | <limit> |
| Turnover | <value> | <value> | <limit> |
| Capacity proxy | <value> | <value> | <limit> |

## Bias and Robustness Checks

- Lookahead/leakage: <passed|failed|not checked>
- Survivorship bias: <passed|failed|not checked>
- Transaction costs: <passed|failed|not checked>
- Slippage/liquidity: <passed|failed|not checked>
- Parameter sensitivity: <passed|failed|not checked>
- Regime split: <passed|failed|not checked>

## Known Limits

- <Why this is not yet a production or investment claim>

## Next Actions

- <owner>: <rerun, paper-trade gate, robustness test, or rejection closeout> by <date or trigger>
