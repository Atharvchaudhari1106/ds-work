# Session 18: Model Evaluation & Improvement (Part 1: Cross Validation)

## Overview
Using a synthetic **4,000-subscriber mobile recharge churn** dataset (`14.10%` churn), this session demonstrates **single holdout-split variance**, why **unshuffled `KFold` fails on sorted data** compared to `StratifiedKFold(shuffle=True)`, and how to pick the **optimal fold count** (`3`, `5`, or `10`) by balancing variance and runtime.

## Files
- [`recharge_cv.ipynb`](./recharge_cv.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`recharge_churn.csv`](./recharge_churn.csv) — Synthetic dataset (`4,000 × 7`, `564` churned = `14.10%`)
- [`holdout_f1.csv`](./holdout_f1.csv) — Test F1 across `random_state = 0..4` + `min`, `max`, `std`
- [`kfold_vs_stratified.csv`](./kfold_vs_stratified.csv) — Per-fold churn rate, F1, mean, and std on data sorted by `plan_type`
- [`best_fold_choice.csv`](./best_fold_choice.csv) — Stratified `3`-, `5`-, and `10`-fold CV comparison + `selected` flag

## Key Results

### Holdout Variance (`holdout_f1.csv`, `random_state = 0..4`)
- `min = 0.4651` | `max = 0.5952` | **spread = `0.1301`** | `std = 0.0471`

### `KFold` vs `StratifiedKFold` on Data Sorted by `plan_type` (`kfold_vs_stratified.csv`)
| Splitter | Churn Rate Range | Churn Std | Mean F1 | F1 Std |
|---|---|---:|---:|---:|
| `KFold (unshuffled)` | `0.0875` – `0.1850` | 0.0371 | 0.4701 | 0.1059 |
| **`StratifiedKFold (shuffled)`** | **`0.1400` – `0.1412`** | **0.0006** | **0.5379** | **0.0373** |

### Stratified Fold Count Selection (`best_fold_choice.csv`)
| `n_folds` | Mean F1 | Std F1 | Runtime (s) | Selected |
|---:|---:|---:|---:|:---:|
| **`3`** | 0.5198 | **0.0187** | **0.4903** | ✅ |
| `5` | 0.5201 | 0.0271 | 0.8807 | — |
| `10` | 0.5400 | 0.0520 | 1.8607 | — |

Selected **`3` folds** (lowest `std_f1` among runs finishing under 2 minutes).
