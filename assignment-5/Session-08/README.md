# Session 8: Regression Algorithms (Part 3: Polynomial Regression)

## Overview
Using Seaborn's `mpg` dataset (`392` clean rows after dropping 6 missing `horsepower` entries), this session demonstrates why a straight line underfits `mpg` vs `horsepower`, compares quadratic and cubic curves, sweeps polynomial degrees `1`–`10` inside a `Pipeline(StandardScaler → PolynomialFeatures → LinearRegression)` (**no Ridge/Lasso**), and analyzes coefficient growth on a log scale.

## Files
- [`mpg_polynomial.ipynb`](./mpg_polynomial.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`mpg_linear_fit.png`](./mpg_linear_fit.png) — Scatter plot + straight-line `LinearRegression` fit
- [`mpg_curves.png`](./mpg_curves.png) — Linear, quadratic, and cubic curves over the test points
- [`degree_scores.csv`](./degree_scores.csv) — Train and test `RMSE` for degrees `1`–`10`
- [`degree_curve.png`](./degree_curve.png) — Train vs test `RMSE` across degrees `1`–`10`
- [`coef_growth.csv`](./coef_growth.csv) — Largest absolute coefficient (`max(|coef_|)`) per degree
- [`coef_growth.png`](./coef_growth.png) — Log-scale bar chart of `max(|coef_|)` across degrees `1`–`10`

## Tasks & Key Results
1. **Task 1 — Linear Fit (`75/25`, `random_state=42`):** `mpg = -0.1625 * horsepower + 40.67` → Train `RMSE = 4.9745` (`R² = 0.6131`), Test `RMSE = 4.6807` (`R² = 0.5656`).
2. **Task 2 — Quadratic & Cubic (`PolynomialFeatures`, unscaled):**
   - Degree 2 (Quadratic): Train `RMSE = 4.4344` (`R² = 0.6926`), Test **`RMSE = 4.1495` (`R² = 0.6586`)**
   - Degree 3 (Cubic, unscaled): Train `RMSE = 4.5652` (`R² = 0.6742`), Test `RMSE = 4.2568` (`R² = 0.6407`)
3. **Task 3 — Scaled `Pipeline` Degree Sweep (`1`–`10`, no Ridge/Lasso):** Adding `StandardScaler` stabilizes high-degree fitting; best test RMSE occurs at **degree `7` (`3.9980` MPG)**, after which test RMSE climbs to `4.2052` (deg `9`) and `4.2200` (deg `10`).
4. **Task 4 — Coefficient Growth (Log Scale):** `max(|coef_|)` stays `6.10`–`8.46` through degree `8`, then **doubles** to **`12.42`** (deg `9`) and **`12.70`** (deg `10`) right as test error turns upward — showing why regularization becomes necessary at higher degrees.

## Charts

![Linear Fit](./mpg_linear_fit.png)

![Polynomial Curves](./mpg_curves.png)

![Degree Curve](./degree_curve.png)

![Coefficient Growth](./coef_growth.png)
