# Session 7: Regression Model Evaluation

## Overview
Building on [`../Session-05/society_units.csv`](../Session-05/society_units.csv), this session compares Simple vs Multiple Linear Regression using `MSE`, `RMSE`, `MAE`, and `R²`, diagnoses residual distributions in a 2×2 grid, groups errors into interpretable unit bands, and demonstrates severe overfitting when adding 30 noise features to unregularized `LinearRegression`.

## Files
- [`regression_evaluation.ipynb`](./regression_evaluation.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`regression_metrics.csv`](./regression_metrics.csv) — Test-set `MSE`, `RMSE`, `MAE`, and `R²` for Simple vs Multiple models
- [`residual_plots.png`](./residual_plots.png) — 2×2 residual diagnostics (separate column per model)
- [`error_bands.csv`](./error_bands.csv) — Multiple model absolute error bands (`< 10`, `10–25`, `> 25` units) + `RMSE` as `%` of mean
- [`overfit_detection.csv`](./overfit_detection.csv) — Clean (3 features) vs Noisy (3 + 30 noise features) train/test `R²` & `RMSE`

## Tasks Completed
1. **Task 2 — Metrics Comparison (`regression_metrics.csv`)**: Split 70/30 (`random_state=42`, `210` train / `90` test) and evaluated both models on the 90 test flats.
2. **Task 3 — Residual Diagnostics (`residual_plots.png`)**: Built a 2×2 grid (Simple in column 1, Multiple in column 2) with residuals vs predicted (`axhline(0)`) and residual histograms on matched scales.
3. **Task 1 — Error Bands (`error_bands.csv`)**: Grouped Multiple model test-set absolute errors into `< 10` (`31` / `34.44%`), `10 to 25` (`34` / `37.78%`), and `> 25` (`25` / `27.78%`) units. Relative RMSE: **`8.69%`** of mean `monthly_units` (`252.48`).
4. **Task 4 — Overfitting Detection (`overfit_detection.csv`)**: Added 30 `np.random.randn` noise columns (`noise_1`..`noise_30`), trained **only `LinearRegression`** (no regularization) on the first `60` rows, and evaluated on the last `90` rows.

## Evaluation Tables

### Simple vs Multiple (`regression_metrics.csv`)
| Model | MSE | RMSE | MAE | R² |
|---|---:|---:|---:|---:|
| Simple (`flat_area_sqft`) | 1428.7412 | 37.7987 | 31.6487 | 0.5921 |
| **Multiple (`flat_area_sqft`, `occupants`, `ac_count`)** | **481.3726** | **21.9402** | **17.8348** | **0.8626** |

### Overfitting Detection (`overfit_detection.csv`, 60 train / 90 test)
| Model | Features | Train R² | Test R² | Train RMSE | Test RMSE |
|---|---:|---:|---:|---:|---:|
| **Clean** | 3 | 0.8229 | **0.8383** | 24.6126 | **22.4112** |
| Noisy (`+ 30` noise cols) | 33 | 0.9453 | **0.0511** | 13.6797 | **54.2906** |

## Residual Diagnostics
![Residual Plots](./residual_plots.png)
