# Causal Uplift Decision Engine

Synthetic learning project built in December 2026 to practise QuantCo Data Science Intern themes. All data are synthetic and generated in code. This is not client or production work.

## Purpose
Estimates heterogeneous treatment effects for a targeted intervention, ranks customers by uplift, and evaluates targeting policies with Qini style gain and profit curves.

## Technologies
Python, Causal Inference, Uplift Modelling, Statistics, Policy Evaluation

## Run
```bash
python3 main.py
python3 -m unittest -v
```

## Design notes
- Deterministic synthetic data with fixed seeds, so results are reproducible.
- Pure Python standard library, no external data or credentials needed.
- Metrics, intervals and decision rules are printed as JSON for review.
- Limitations, assumptions and next steps are documented in ARCHITECTURE.md.

## What this demonstrates
Translating a business question into a measurable statistical problem, combining and transforming data, building and evaluating models, and communicating uncertainty and trade offs clearly.
