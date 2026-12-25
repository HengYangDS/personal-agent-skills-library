---
name: quant-experiment-admission
description: Use when admitting, designing, or promoting quant finance experiments, backtests, features, factors, strategies, or research pilots.
---

# Quant Experiment Admission

Decide what a quant experiment is allowed to establish, not whether attractive numbers justify real money. The complete MIT [Trading Strategy & Backtest Review](references/trading-strategy-review/skill.md), both complete worked examples and original validator from `Viprasol-Tech/trading-strategy-review` at `a74f131e64bfe6816152758518214d08b4dfab94` are retained unchanged. No stable release was observed. This is a complete same-task forward adaptation, not proof of the old card's upstream ancestry.

## State the experiment contract

Read the full publisher review before evaluating a backtest, signal/feature, strategy or pilot. Identify hypothesis, asset/universe, bar/session/timezone, capital/exposure assumptions, data class, event/availability time, code/run identity, metric definition, baseline, trial count, untouched evaluation split, stop rule and permitted conclusion. Preserve the project's approved research/quality contract; missing facts are gaps, not fabricated estimates.

Separate research/workflow validation, retrospective performance, paper execution and a live-trading request. A file, dashboard or successful simulation does not prove market edge, production readiness or permission to trade.

## Apply the complete methodological review

Use all relevant publisher failure modes, including look-ahead, survivorship, parameter/data snooping, multiple testing, fills, costs, impact/capacity, regimes, holdouts, sizing, leverage/liquidation, borrow/funding, timezones, repainting, tuned exits and statistical uncertainty. Cite actual code/data/run records for findings; absent code or returns prevents code-level or metric confirmation.

- Validate source/fallback classification and complete input → transformation → result lineage first. Actual observed data is not necessarily point-in-time or entitled for the intended use.
- Check that train/validation/test windows and availability times are causal; preprocessing fits within each training fold. Track all attempted configs, including discarded trials, and keep the final holdout untouched.
- Bind price/execution timing, slippage/spread/commission, financing/borrow/funding, margin/liquidation and capacity to the instrument and intended size. The publisher's one-bar-shift example removes same-row information leakage; it does not by itself model a next-open fill, intrabar path or limit-order execution.
- Recompute reported metrics only from verified return/trade series with explicit frequency, risk-free/MAR convention, costs, exposure and annualization assumptions. High Sharpe, a smooth curve, trade counts, participation percentages and `PBO > 0.5` are review signals/examples, not universal admission thresholds or proof of a specific defect.
- DSR/PBO need the actual trial population, dependence/split assumptions and return-distribution evidence. Do not invent a corrected probability from a headline Sharpe or hide missing trial count. Compare regimes, baseline and sensitivity under the actual research contract.

Original examples predict degradation for their fabricated strategies; those predictions are not measurements for the user's strategy. Severity follows evidence and consequence, not copied example labels. Missing information cannot establish account ruin or a detected bug; an established critical validity/safety failure blocks promotion until corrected.

## Admission decision

Return exactly one existing label with its scope, reasons, evidence paths, permitted next action and unresolved requirements:

| Label | Meaning |
| --- | --- |
| `admit` | The specified bounded experiment has the required data/lineage and controls for its stated interpretation. Not an investment recommendation or permission for live execution. |
| `needs_data` | Required observations, coverage, availability/entitlement or metric inputs are missing or unusable. Name the exact missing data. |
| `needs_lineage` | Data/results may exist, but source/run/transform/delivered-byte identity is incomplete or contradictory. Name the broken edge. |
| `sample_only` | Synthetic, sample or fallback inputs qualify only a workflow/synthetic-method test; no real-market conclusion follows. |
| `reject` | An established hard validity/safety failure or the proposed interpretation violates the experiment contract. Cite the evidence and correction/re-entry condition. |

Apply `reject` for an established blocking defect, `sample_only` for a valid synthetic workflow scope, then the relevant unresolved data/lineage label. If several gaps coexist, select the current next-action blocker and list the others; never conceal them behind `admit`.

## Findings and re-entry

Follow the full publisher findings summary, per-finding rationale/verification/fix, metric sanity checks and verdict, adding the admission label above. Do not lower a project requirement merely because a generic template passes. Re-entry requires the corrected input/code, fresh exact run receipt and relevant controls; a source note or new score alone is insufficient.

The original [Python example](references/trading-strategy-review/examples/ma-crossover-review.md), [Pine example](references/trading-strategy-review/examples/pine-rsi-review.md) and [validator](references/trading-strategy-review/scripts/validate_skill.py) remain complete. The validator checks packaging/frontmatter/examples only; it cannot validate a strategy, return series, causal split or investment conclusion. Referenced Viprasol engines are optional separate tools, not auto-installed dependencies.

## Effect and reporting boundary

Default to read-only methodological review. No broker/account access, orders, fund movement, live deployment, credential configuration, extra model or remote write is authorized by this Skill. Preserve existing local research/output ownership and user-selected runtimes. State facts, evidence, missing inputs and the next permitted step.

Educational methodological review, not financial advice. Even a correctly validated backtest or admitted research experiment does not guarantee live performance; live-trading approval and actual operating controls are separate requirements.
