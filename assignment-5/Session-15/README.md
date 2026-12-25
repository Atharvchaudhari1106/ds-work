# Session 15: Classification Algorithms (Part 6: Boosting)

## Overview
Using Seaborn's `titanic` dataset (`891` rows, imputed & one-hot encoded to `10` features), this session covers **weak → strong learners (`DecisionTree` stump vs `AdaBoostClassifier`)**, **staged accuracy diagnostics (`GradientBoostingClassifier.staged_predict`)**, a **4-model ensemble comparison**, and exporting the best model (`titanic_boost.joblib`).

## Files
- [`titanic_boosting.ipynb`](./titanic_boosting.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`titanic_ready.csv`](./titanic_ready.csv) — Prepared Titanic dataset (`891 × 11`, `0` NaNs)
- [`adaboost_vs_stump.csv`](./adaboost_vs_stump.csv) — `max_depth=1` stump vs `AdaBoostClassifier(n_estimators=50)`
- [`gb_staged_accuracy.png`](./gb_staged_accuracy.png) — Train & test accuracy across all 200 boosting stages
- [`boosting_compare.csv`](./boosting_compare.csv) — Decision Tree vs Random Forest vs AdaBoost vs Gradient Boosting
- [`titanic_boost.joblib`](./titanic_boost.joblib) — Saved best model (`GradientBoostingClassifier(n_estimators=200)`)

## Key Results (`75/25`, stratified, `random_state=42`)

### Weak Stump vs AdaBoost (`adaboost_vs_stump.csv`)
| Model | Train Accuracy | Test Accuracy |
|---|---:|---:|
| `DecisionTree stump (max_depth=1)` | 0.7934 | 0.7668 |
| **`AdaBoostClassifier (n=50, lr=1.0)`** | **0.8234** | **0.7713** |

- **First 5 `estimator_weights_`:** `[1.345623, 0.720032, 0.206301, 0.289123, 0.360393]`

### Full Comparison (`boosting_compare.csv`)
| Model | Train Acc | Test Acc | Train Time (s) |
|---|---:|---:|---:|
| `DecisionTreeClassifier` | 0.98054 | 0.73991 | 0.00261 |
| `AdaBoostClassifier (n=50)` | 0.82335 | 0.77130 | 0.04898 |
| `RandomForestClassifier (n=100)` | 0.98054 | 0.78475 | 0.09305 |
| **`GradientBoostingClassifier (n=200)`** | 0.93114 | **0.79372** | 0.11013 |

- **Staged peak:** **`0.8161`** test accuracy at **tree `#87`** (vs `0.7937` at tree `#200`).
- **Invented passengers (`titanic_boost.joblib`):**
  - 1st class female, age `24`, fare `120.0`, `C` → **`99.49%` Survived (`1`)**
  - 3rd class male, age `32`, fare `7.8`, `S` → **`16.62%` Did Not Survive (`0`)**
  - 2nd class male, age `6`, fare `26.0`, `S` → **`89.49%` Survived (`1`)**

## Staged Accuracy Curve
![Gradient Boosting Staged Accuracy](./gb_staged_accuracy.png)
