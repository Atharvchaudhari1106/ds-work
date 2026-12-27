# Session 19: Model Evaluation & Improvement (Part 2: Hyperparameter Tuning)

## Overview
Building on Session 18's `recharge_churn.csv` dataset (`4,000` subscribers, `14.10%` churn), this session tunes both a **Random Forest** (`RandomizedSearchCV`) and an **SVM Pipeline** (`StandardScaler` + `SVC` via `GridSearchCV`) without touching the test set during tuning, compares **class weights** vs **`SMOTE` oversampling** (train rows only), evaluates the **train–CV–test F1 generalization gap**, saves the lower-gap model as `churn_final.joblib`, and predicts churn for 3 invented subscribers.

## Files
- [`recharge_tuning.ipynb`](./recharge_tuning.ipynb) — Executed Jupyter notebook covering all 4 tasks + visual summary
- [`recharge_churn.csv`](./recharge_churn.csv) — Subscriber churn dataset reused from Session 18 (`4,000 × 7`, `564` churned = `14.10%`)
- [`svm_grid_results.csv`](./svm_grid_results.csv) — `GridSearchCV` results (`params`, `mean_test_score`, `rank_test_score`) for the SVM `Pipeline`
- [`imbalance_compare.csv`](./imbalance_compare.csv) — Test precision, recall, and F1 for tuned RF (as is, `class_weight='balanced'`, and `SMOTE` on train only)
- [`tuning_gap.csv`](./tuning_gap.csv) — Train F1, 3-fold CV F1, Test F1, and train-to-test gap comparison for tuned RF vs tuned SVM
- [`churn_final.joblib`](./churn_final.joblib) — Saved best-generalizing pipeline (**Tuned SVM Pipeline**, smaller gap = `0.1490`)
- [`tuning_comparison.png`](./tuning_comparison.png) — Summary chart comparing imbalance handling and generalization gaps

![Session 19 Summary Chart](./tuning_comparison.png)

## Key Results

### Task 1 — `RandomizedSearchCV` on `RandomForestClassifier` (`cv=3`, `n_iter=10`, `scoring='f1'`)
- **Best parameters:** `{'n_estimators': 200, 'min_samples_leaf': 3, 'max_depth': None}`
- **Best CV F1:** `0.5327`

### Task 2 — `GridSearchCV` on `Pipeline(StandardScaler, SVC)` (`svm_grid_results.csv`)
| Rank | Params | Mean CV F1 |
|---:|---|---:|
| **1** | `{'svc__C': 5, 'svc__gamma': 'scale'}` | **0.5485** |
| 2 | `{'svc__C': 1, 'svc__gamma': 'scale'}` | 0.5202 |
| 3 | `{'svc__C': 5, 'svc__gamma': 0.05}` | 0.5112 |
| 4 | `{'svc__C': 1, 'svc__gamma': 0.05}` | 0.5001 |
| 5 | `{'svc__C': 0.5, 'svc__gamma': 'scale'}` | 0.4993 |
| 6 | `{'svc__C': 0.5, 'svc__gamma': 0.05}` | 0.4773 |

### Task 3 — Imbalance Handling on Tuned Random Forest (`imbalance_compare.csv`)
| Method | Test Precision | Test Recall | Test F1 |
|---|---:|---:|---:|
| Tuned RF (as is) | **0.6494** | 0.3546 | 0.4587 |
| **Tuned RF (`class_weight='balanced'`)** | 0.4745 | **0.6596** | **0.5519** |
| Tuned RF (`SMOTE` on train only) | 0.4971 | 0.6099 | 0.5478 |

`SMOTE(random_state=42)` balanced the training split from `{0: 2577, 1: 423}` to `{0: 2577, 1: 2577}` without touching the test set.

### Task 4 — Generalization Gap (`tuning_gap.csv`) & Final Model Selection
| Model | Train F1 | 3-Fold CV F1 | Test F1 | Train–Test Gap | Selected |
|---|---:|---:|---:|---:|:---:|
| Tuned Random Forest | 0.7262 | 0.5327 | 0.4587 | 0.2675 | — |
| **Tuned SVM (Pipeline)** | **0.5967** | **0.5485** | 0.4476 | **0.1490** | ✅ |

Saved **Tuned SVM (Pipeline)** as `churn_final.joblib` (smaller train-to-test gap).

### Predictions for 3 Invented Subscribers (`churn_final.joblib`)
| `user_id` | Tenure (mo) | Recharge (INR) | Data (GB) | Complaints (90d) | Plan | Prediction | Decision Score |
|---|---:|---:|---:|---:|---|---|---:|
| `NEW001` | 2 | 199 | 52.0 | 5 | `Prepaid_Basic` | **1 (Churn — High Risk)** | `3.6945` |
| `NEW002` | 18 | 399 | 28.5 | 2 | `Prepaid_Plus` | 0 (Retain — Low Risk) | `-1.3014` |
| `NEW003` | 54 | 999 | 16.0 | 0 | `Postpaid` | 0 (Retain — Low Risk) | `-1.0731` |
