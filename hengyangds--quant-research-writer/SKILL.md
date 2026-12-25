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

## Complete publisher methods

This maintained package integrates the complete MIT-licensed `backtesting-frameworks` and `risk-metrics-calculation` methods from `wshobson/agents` at immutable commit `46891e7e60da0e52baf1050b7b6391b64e84c6d9`. No stable release was observed. These are same-role methodological additions, not proof that the earlier local entry descended from that publisher. All earlier instructions, templates, UI metadata and consumer choices remain. Read the relevant complete worked reference before using its method.

Apply these methods to explain the evidence in a research report; they do not authorize trading, account access, dependencies, external publication or a new backtest engine. Use the existing project's tools and approved contract. Publisher code is illustrative, not a tested implementation for this project: verify units, frequency, indexing, execution timing and metric convention against the actual inputs. `num_trades` in a return-series example counts nonzero-return bars, not necessarily fills. Do not confuse CAGR-based and arithmetic-excess-return Sharpe, signed-return quantiles and positive-loss VaR, conditional negative-return deviation and all-observation downside deviation, or in-sample bootstrap uncertainty and predictive evidence. State the chosen convention and unresolved gaps; do not silently turn a default or an example into an admission threshold.

For a claim about real-market validity, experiment promotion or a live pilot, load the complete permitted `quant-experiment-admission` Skill and its publisher review, then use its exact existing label. The report does not replace that decision. Missing inputs remain missing; high metrics are not permission to trade.

- Backtest methods and original entry: [complete entry](references/wshobson/backtesting-frameworks/ENTRY.md), [worked examples](references/wshobson/backtesting-frameworks/references/details.md).
- Portfolio/risk methods and original entry: [complete entry](references/wshobson/risk-metrics-calculation/ENTRY.md), [worked examples](references/wshobson/risk-metrics-calculation/references/details.md).
- Source and adaptation notice: [NOTICE](NOTICE.md), with the exact [publisher license](references/wshobson/LICENSE).

# Backtesting Frameworks

Build robust, production-grade backtesting systems that avoid common pitfalls and produce reliable strategy performance estimates.

## When to Use This Skill

- Developing trading strategy backtests
- Building backtesting infrastructure
- Validating strategy performance
- Avoiding common backtesting biases
- Implementing walk-forward analysis
- Comparing strategy alternatives

## Core Concepts

### 1. Backtesting Biases

| Bias             | Description               | Mitigation              |
| ---------------- | ------------------------- | ----------------------- |
| **Look-ahead**   | Using future information  | Point-in-time data      |
| **Survivorship** | Only testing on survivors | Use delisted securities |
| **Overfitting**  | Curve-fitting to history  | Out-of-sample testing   |
| **Selection**    | Cherry-picking strategies | Pre-registration        |
| **Transaction**  | Ignoring trading costs    | Realistic cost models   |

### 2. Proper Backtest Structure

```
Historical Data
      │
      ▼
┌─────────────────────────────────────────┐
│              Training Set               │
│  (Strategy Development & Optimization)  │
└─────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────┐
│             Validation Set              │
│  (Parameter Selection, No Peeking)      │
└─────────────────────────────────────────┘
      │
      ▼
┌─────────────────────────────────────────┐
│               Test Set                  │
│  (Final Performance Evaluation)         │
└─────────────────────────────────────────┘
```

### 3. Walk-Forward Analysis

```
Window 1: [Train──────][Test]
Window 2:     [Train──────][Test]
Window 3:         [Train──────][Test]
Window 4:             [Train──────][Test]
                                     ─────▶ Time
```

## Detailed worked examples and patterns

Detailed sections (starting with `## Implementation Patterns`) live in `references/wshobson/backtesting-frameworks/references/details.md`. Read that file when the navigation summary above is insufficient.

## Best Practices

### Do's

- **Use point-in-time data** - Avoid look-ahead bias
- **Include transaction costs** - Realistic estimates
- **Test out-of-sample** - Always reserve data
- **Use walk-forward** - Not just train/test
- **Monte Carlo analysis** - Understand uncertainty

### Don'ts

- **Don't overfit** - Limit parameters
- **Don't ignore survivorship** - Include delisted
- **Don't use adjusted data carelessly** - Understand adjustments
- **Don't optimize on full history** - Reserve test set
- **Don't ignore capacity** - Market impact matters

# Risk Metrics Calculation

Comprehensive risk measurement toolkit for portfolio management, including Value at Risk, Expected Shortfall, and drawdown analysis.

## When to Use This Skill

- Measuring portfolio risk
- Implementing risk limits
- Building risk dashboards
- Calculating risk-adjusted returns
- Setting position sizes
- Regulatory reporting

## Core Concepts

### 1. Risk Metric Categories

| Category          | Metrics         | Use Case             |
| ----------------- | --------------- | -------------------- |
| **Volatility**    | Std Dev, Beta   | General risk         |
| **Tail Risk**     | VaR, CVaR       | Extreme losses       |
| **Drawdown**      | Max DD, Calmar  | Capital preservation |
| **Risk-Adjusted** | Sharpe, Sortino | Performance          |

### 2. Time Horizons

```
Intraday:   Minute/hourly VaR for day traders
Daily:      Standard risk reporting
Weekly:     Rebalancing decisions
Monthly:    Performance attribution
Annual:     Strategic allocation
```

## Detailed patterns and worked examples

Detailed pattern documentation lives in `references/wshobson/risk-metrics-calculation/references/details.md`. Read that file when the navigation tier above is insufficient.

## Best Practices

### Do's

- **Use multiple metrics** - No single metric captures all risk
- **Consider tail risk** - VaR isn't enough, use CVaR
- **Rolling analysis** - Risk changes over time
- **Stress test** - Historical and hypothetical
- **Document assumptions** - Distribution, lookback, etc.

### Don'ts

- **Don't rely on VaR alone** - Underestimates tail risk
- **Don't assume normality** - Returns are fat-tailed
- **Don't ignore correlation** - Increases in stress
- **Don't use short lookbacks** - Miss regime changes
- **Don't forget transaction costs** - Affects realized risk
