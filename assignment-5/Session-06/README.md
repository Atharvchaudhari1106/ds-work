# Session 6: Regression Algorithms (Part 2: Multiple Linear Regression)

## Overview
Building directly on [`../Session-05/society_units.csv`](../Session-05/society_units.csv), this session covers **Multiple Linear Regression**, **normal-equation matrix verification** (`np.linalg.solve(X.T @ X, X.T @ y)`), **multicollinearity detection via VIF (`statsmodels`)**, and **standardized feature-importance ranking**.

## Files
- [`society_multi_regression.ipynb`](./society_multi_regression.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`coef_table.csv`](./coef_table.csv) — Intercept, coefficients, and plain-English unit interpretations
- [`matrix_vs_sklearn.csv`](./matrix_vs_sklearn.csv) — Exact comparison between `np.linalg.solve` and `LinearRegression` (`max |diff| = 1.22e-12`)
- [`vif_before_after.csv`](./vif_before_after.csv) — VIF values and hand-computed NumPy MSE before & after dropping the highest-VIF feature
- [`feature_ranking.png`](./feature_ranking.png) — Bar chart of absolute standardized coefficients (descending)
- [`society_multi_model.joblib`](./society_multi_model.joblib) — Saved reduced standardized `LinearRegression` model

## Tasks Completed
1. **Task 1 — Full Model & Interpretation (`coef_table.csv`)**: Split 80/20 (`random_state=42`, `240` train / `60` test) and fitted `LinearRegression` on `flat_area_sqft`, `carpet_area_sqft`, `occupants`, and `ac_count`.
2. **Task 2 — Matrix Solution vs `sklearn` (`matrix_vs_sklearn.csv`)**: Built `[1, X]` in NumPy, computed `np.linalg.solve(X.T @ X, X.T @ y)`, verified `np.allclose(..., atol=1e-6) == True` (`max |diff| = 1.22e-12`).
3. **Task 3 — VIF & Multicollinearity Fix (`vif_before_after.csv`)**: Computed VIF with `statsmodels`' `variance_inflation_factor` (`sm.add_constant`). Dropped **`flat_area_sqft`** (highest VIF = **`32.7351`**), collapsing `carpet_area_sqft` VIF from **`32.7152`** to **`1.0030`**.
4. **Task 4 — Standardized Ranking & Export**: Fitted `StandardScaler` on training rows, refit the reduced model (`R²`: train `0.8122`, test `0.8613`), saved [`feature_ranking.png`](./feature_ranking.png), and exported [`society_multi_model.joblib`](./society_multi_model.joblib) (reload verified).

## VIF Before vs After

| Feature | VIF Before | VIF After | Dropped |
|---|---:|---:|:---:|
| `flat_area_sqft` | 32.7351 | — | ✅ |
| `carpet_area_sqft` | 32.7152 | **1.0030** | — |
| `occupants` | 1.0190 | **1.0184** | — |
| `ac_count` | 1.0241 | **1.0170** | — |

- **NumPy MSE (before → after):** Train `595.7790 → 660.2653` | Test `467.4704 → 486.9816`

## Feature Importance Ranking
![Feature Ranking](./feature_ranking.png)
