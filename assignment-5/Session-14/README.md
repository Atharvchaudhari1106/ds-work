# Session 14: Classification Algorithms (Part 5: Support Vector Machines)

## Overview
Using `load_breast_cancer()` (`569` samples, `30` features), this session demonstrates **why SVMs require feature scaling**, compares `'linear'`, `'rbf'`, and `'poly' (degree=3)` kernels (accuracy, support vectors, and runtime), visualizes 2D decision boundaries via `DecisionBoundaryDisplay.from_estimator`, and manually tunes `(C, gamma)` for `'rbf'` **without `GridSearchCV`**.

## Files
- [`svm_kernels.ipynb`](./svm_kernels.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`svm_scaling.csv`](./svm_scaling.csv) — Raw vs `StandardScaler` test accuracy and training time for `SVC(kernel='linear')`
- [`kernel_compare.csv`](./kernel_compare.csv) — Train/test accuracy, support vectors (`n_support_`), and training time for `linear`, `rbf`, `poly (degree=3)`
- [`kernel_boundaries.png`](./kernel_boundaries.png) — Side-by-side 2D decision boundaries (`mean radius` vs `mean texture`) with test points overlaid
- [`svm_grid.csv`](./svm_grid.csv) — Validation accuracy for all 9 `(C, gamma)` RBF pairs (manual loop, no `GridSearchCV`)

## Key Results

### Raw vs `StandardScaler` (`svm_scaling.csv`)
| Preprocessing | Test Accuracy | Training Time (s) |
|---|---:|---:|
| Raw (unscaled) | 0.95105 | 0.35280 |
| **`StandardScaler`** | **0.98601** | **0.00142** (**248× faster!**) |

### Kernel Comparison (`kernel_compare.csv`)
| Kernel | Train Acc | Test Acc | Total SVs | Per Class | Train Time (s) |
|---|---:|---:|---:|---|---:|
| **`linear`** | **0.99061** | **0.98601** | **34** | `[15, 19]` | 0.00148 |
| `rbf` | 0.97887 | 0.97902 | 96 | `[50, 46]` | 0.00150 |
| `poly (degree=3)` | 0.91549 | 0.90210 | 136 | `[69, 67]` | 0.00168 |

### Manual `(C, gamma)` RBF Tuning (no `GridSearchCV`)
- **Best validation pair:** `C = 1.0, gamma = 'scale'` → validation accuracy **`1.0000`** *(also tied by `(1, 0.01)` and `(10, 0.01)`)*
- **Final test accuracy (refit on full training set, evaluated once):** **`0.9790` (`140/143`)**

## Decision Boundaries
![SVM Kernel Decision Boundaries](./kernel_boundaries.png)
