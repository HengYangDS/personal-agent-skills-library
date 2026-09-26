---
name: quant-experiment-admission
description: Use when admitting, designing, or promoting quant finance experiments, backtests, features, factors, strategies, or research pilots.
---

# Quant Experiment Admission

Admit quant experiments only when the evidence boundary is explicit.

## Workflow

1. State hypothesis, data class, metric, baseline, stop rule, and allowed interpretation.
2. Identify whether data is real, manual CSV, provider-backed, synthetic, or fallback.
3. Require contract checks and lineage before promotion.
4. Separate workflow validation from market or investment conclusions.

## Admission Decision

Use `admit`, `needs_data`, `needs_lineage`, `sample_only`, or `reject`.
