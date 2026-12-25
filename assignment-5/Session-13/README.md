# Session 13: Classification Algorithms (Part 4: Random Forest)

## Overview
Using a synthetic **3,000-order Ahmedabad tiffin delivery** dataset (`23.97%` late), this session compares a single `DecisionTreeClassifier` against `RandomForestClassifier`, tunes `16` `(n_estimators, max_depth)` combinations with `oob_score=True`, selects the best model **strictly by `oob_score`**, visualizes `feature_importances_`, and saves the model for inference.

## Files
- [`tiffin_forest.ipynb`](./tiffin_forest.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`tiffin_orders.csv`](./tiffin_orders.csv) — Synthetic dataset (`3,000 × 6`)
- [`tree_vs_forest.csv`](./tree_vs_forest.csv) — Single tree vs 100-tree forest accuracy & gap
- [`forest_tuning.csv`](./forest_tuning.csv) — All 16 `(n_estimators, max_depth)` combos with train, OOB, and test accuracy
- [`forest_heatmap.png`](./forest_heatmap.png) — Test accuracy heatmap across the tuning grid
- [`tiffin_importance.png`](./tiffin_importance.png) — Bar chart of best OOB forest `feature_importances_`
- [`tiffin_late_rf.joblib`](./tiffin_late_rf.joblib) — Saved best OOB Random Forest (`n_estimators=200, max_depth=5`)

## Key Results

### Tree vs Forest (`tree_vs_forest.csv`, `75/25` stratified)
| Model | Train Accuracy | Test Accuracy | Gap |
|---|---:|---:|---:|
| `DecisionTreeClassifier` | 1.0000 | 0.7373 | 0.2627 |
| **`RandomForestClassifier (n=100)`** | 1.0000 | **0.7840** | **0.2160** |

### Best Model Selected by **OOB Score**
- **`n_estimators = 200, max_depth = 5`** → `oob_score =` **`0.7991`** | `train_acc = 0.8129` | `test_acc = 0.7853` *(gap only `0.0276`!)*
- *(Strictly chosen by OOB score, not test accuracy.)*
- **Top feature importances:** `distance_km` (**`0.4692`**), `kitchen_queue` (**`0.2933`**), `rain` (**`0.1554`**) — `91.8%` combined!

### Sample Predictions (`tiffin_late_rf.joblib`)
| Order | `P(late)` | Prediction |
|---|---:|---:|
| `(1.5 km, 12h, dry, queue=2, Navrangpura)` | 0.0658 | `0` (On Time) |
| `(6.0 km, 13h, dry, queue=9, Satellite)` | 0.1358 | `0` (On Time) |
| `(10.5 km, 20h, rain, queue=14, Maninagar)` | **0.6448** | **`1` (Late)** |

## Charts

![Random Forest Heatmap](./forest_heatmap.png)

![Feature Importances](./tiffin_importance.png)
