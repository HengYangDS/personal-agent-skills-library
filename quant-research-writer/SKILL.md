---
name: quant-research-writer
description: Use when writing quant finance research memos, factor notes, market data reviews, backtest reports, portfolio or risk analysis, or experiment summaries where data lineage and claim boundaries matter.
---

# Quant Research Writer

## Overview

Quant research writing must separate market facts, dataset facts, derived features, model inference, backtest results, and investment claims. Treat lineage and admissible interpretation as part of the writing contract.

## When To Use

- Use for factor research, market-data reviews, feature analysis, backtest reports, portfolio/risk memos, strategy experiment notes, and quant research closeouts.
- Use when a report mentions symbols, date ranges, OHLCV, vendors, fallback data, factors, labels, metrics, backtests, Sharpe, drawdown, IC, turnover, costs, slippage, risk, or live/paper trading.
- Do not use for generic data engineering docs unless the output makes quant research or market-data claims.

## Workflow

1. State the research question, hypothesis, universe, time range, data source, fallback flag, and allowed interpretation.
2. Require market-data contract and lineage before making research conclusions.
3. Separate evidence into raw data, cleaned data, features, labels, model output, backtest, and portfolio/risk layers.
4. Report metrics with baseline, sample size, transaction-cost assumption, leakage checks, and failure modes.
5. Mark claims as workflow validation, research hypothesis, paper-trading candidate, or production/investment claim.
6. Close with promotion decision, missing evidence, and next experiment.

## Templates

- `assets/templates/quant-research-memo.md`
- `assets/templates/market-data-review.md`
- `assets/templates/factor-experiment-note.md`
- `assets/templates/backtest-review.md`

## Completion Gate

- Data source, vendor/manual/public/fallback status, universe, and date range are explicit.
- Metrics are tied to baseline, costs, sample, and leakage/risk checks.
- Investment or production claims are blocked unless evidence supports that promotion state.
