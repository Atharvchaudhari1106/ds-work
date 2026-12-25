# Session 17: Classification Evaluation Metrics (Part 2)

## Overview
Building directly on [`../Session-16/upi_fraud.csv`](../Session-16/upi_fraud.csv), this session evaluates `DummyClassifier(strategy='prior')`, `LogisticRegression`, and `RandomForestClassifier(n_estimators=100, max_depth=8)` using threshold-free probability metrics: **ROC curves & `ROC-AUC`**, **Precision–Recall curves & `PR-AUC` (`average_precision_score`)**, and **`log_loss`** (strictly using `predict_proba` outputs).

## Files
- [`upi_fraud_curves.ipynb`](./upi_fraud_curves.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`fraud_roc.png`](./fraud_roc.png) — ROC curves with AUC in the legend + diagonal baseline
- [`fraud_pr.png`](./fraud_pr.png) — Precision–Recall curves with `average_precision_score` + test fraud-rate no-skill line
- [`fraud_eval_summary.csv`](./fraud_eval_summary.csv) — Full comparison table including `best_for`

## Evaluation Summary (`fraud_eval_summary.csv`, `n_test = 1,500`, `6.27%` fraud)

| Model | Accuracy | Recall | ROC-AUC | PR-AUC | Log Loss | `best_for` |
|---|---:|---:|---:|---:|---:|---|
| `DummyClassifier (prior)` | 0.9373 | 0.0000 | 0.5000 | 0.0627 | 0.2342 | `none` |
| **`LogisticRegression`** | **0.9387** | 0.0745 | **0.8169** | **0.2844** | **0.1916** | `accuracy, roc_auc, pr_auc, log_loss` |
| `RandomForest` | 0.9333 | **0.0851** | 0.8115 | 0.2622 | 0.1948 | `recall` |

## Curves

![ROC Curves](./fraud_roc.png)

![Precision-Recall Curves](./fraud_pr.png)
