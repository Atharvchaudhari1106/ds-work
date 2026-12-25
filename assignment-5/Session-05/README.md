# Session 5: Regression Algorithms (Part 1: Regression Foundations)

## Overview
This session covers **Simple Linear Regression (`y = mx + c`)**, **linearity checks (Pearson `r`)**, **scatter + regression line visualization**, and **manual MSE cost curve exploration** using a synthetic housing society electricity dataset (`300` flats) in [`society_regression.ipynb`](./society_regression.ipynb).

## Files
- [`society_regression.ipynb`](./society_regression.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`society_units.csv`](./society_units.csv) — Synthetic dataset (`300 × 5`: `flat_area_sqft`, `carpet_area_sqft`, `occupants`, `ac_count`, `monthly_units`)
- [`area_vs_units.png`](./area_vs_units.png) — Scatter plot + fitted OLS regression line with equation `y = mx + c`
- [`cost_curve.png`](./cost_curve.png) — Manual NumPy MSE cost curve against slope `m` (`0.04`–`0.20`, step `0.01`)

## Tasks Completed
1. **Task 2 — Data Generation (`society_units.csv`)**: Generated 300 flats (`np.random.seed(42)`) with `flat_area_sqft` (`500`–`1800`), `carpet_area_sqft` (`75%`–`90%` of flat area), `occupants` (`1`–`6`), `ac_count` (`0`–`3`), and `monthly_units = 40 + 0.12 × flat_area_sqft + 14 × occupants + 18 × ac_count + N(0, 25)`.
2. **Task 3 — Simple `LinearRegression`**: Fitted `monthly_units` on `flat_area_sqft` only (`y = 0.1164x + 120.48`, `r = 0.7497`, `R² = 0.5620`). Prediction for a `1,200 sqft` flat: `model.predict()` = **`260.1335`**, manual `m × 1200 + c` = **`260.1335`** (`diff = 0.00e+00`).
3. **Task 4 — Scatter + Regression Line (`area_vs_units.png`)**: Plotted observed flats with the OLS line computed from `np.linspace` passed through `model.predict()`, axis labels in units, and equation box on the chart.
4. **Task 1 — Manual MSE Cost Curve (`cost_curve.png`)**: Computed MSE manually across slopes `0.04` to `0.20` (step `0.01`) with intercept fixed at `c = 120.4814`. Lowest grid point: **`m = 0.12`** (`MSE = 1,559.22`) vs OLS slope **`m = 0.116377`** (`MSE = 1,540.13`), difference **`0.003623`**.

## Charts

![Area vs Monthly Units](./area_vs_units.png)

![MSE Cost Curve vs Slope](./cost_curve.png)
