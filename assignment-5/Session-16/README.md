# Session 16: Classification Evaluation Metrics (Part 1)

## Overview
Using a synthetic **6,000-transaction UPI fraud** dataset (`6.27%` fraud rate, calibrated so `p.mean() = 0.0600`), this session demonstrates **why accuracy misleads on imbalanced data**, visualizes confusion matrices with explicit `TN / FP / FN / TP` cell labels, implements `manual_metrics(tn, fp, fn, tp)` in pure Python arithmetic, and verifies every metric against `sklearn.metrics` via `np.isclose`.

## Files
- [`upi_fraud_metrics.ipynb`](./upi_fraud_metrics.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`upi_fraud.csv`](./upi_fraud.csv) — Synthetic dataset (`6,000 × 8`, `376` fraudulent transactions = `6.27%`)
- [`upi_confusion.png`](./upi_confusion.png) — Side-by-side confusion matrix heatmaps with `TN`, `FP`, `FN`, `TP` labels
- [`fraud_metrics.csv`](./fraud_metrics.csv) — Two-row verification table (`model, tn, fp, fn, tp, accuracy, precision, recall, f1`)

## Results Summary (`fraud_metrics.csv`, `75/25` stratified, `n_test = 1,500`)

| Model | TN | FP | FN | TP | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `LogisticRegression` | 1401 | 5 | 87 | 7 | **0.9387** | **0.5833** | 0.0745 | 0.1321 |
| `RandomForest` | 1392 | 14 | 86 | 8 | 0.9333 | 0.3636 | **0.0851** | **0.1379** |

- **All `np.isclose` checks passed:** `[True, True, True, True]` for both models against `accuracy_score`, `precision_score`, `recall_score`, and `f1_score`.
- **Key insight:** Both models achieve `~93–94%` accuracy at the default `0.5` threshold yet miss `86–87` of `94` actual fraud cases — directly motivating threshold tuning and ROC/PR curves next!

## Confusion Matrices
![UPI Fraud Confusion Matrices](./upi_confusion.png)
