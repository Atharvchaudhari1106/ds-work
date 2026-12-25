# Session 9: Regularization Techniques (Part 1: L1 & L2)

## Overview
Using Seaborn's `mpg` dataset (`392` clean rows) expanded to **34 degree-3 polynomial features** (`horsepower`, `weight`, `displacement`, `acceleration`), this session compares unregularized `LinearRegression` against `Ridge` (L2), `Lasso` (L1), and `ElasticNet` (L1 + L2), visualizes coefficient shrinkage on a log scale, and sweeps Lasso `alpha` across 20 log-spaced values.

## Files
- [`mpg_regularization.ipynb`](./mpg_regularization.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`regularization_compare.csv`](./regularization_compare.csv) — Train/test `RMSE`, exact zero coefficient count, and `max |coef_|` for all 4 models
- [`coef_shrinkage.png`](./coef_shrinkage.png) — Log-scale sorted `|coef_| + 1e-6` comparison chart
- [`lasso_alpha_sweep.png`](./lasso_alpha_sweep.png) — Two-panel sweep of non-zero coefs and test `RMSE` vs `alpha`
- [`mpg_lasso.joblib`](./mpg_lasso.joblib) — Saved best Lasso model (`alpha = 0.029764`, `11/34` non-zero coefs)

## Regularization Comparison (`regularization_compare.csv`)

| Model | Train RMSE (MPG) | Test RMSE (MPG) | Exact Zeros | `max |coef_|` |
|---|---:|---:|---:|---:|
| `LinearRegression (unreg.)` | 3.2912 | 4.2808 | 0 | 364.0335 |
| `Ridge (alpha=1.0)` | 3.7087 | 3.8871 | 0 | 4.8915 |
| **`Lasso (alpha=0.1)`** | 3.9298 | **3.8814** | **25** | 3.5515 |
| `ElasticNet (alpha=0.1, l1=0.5)` | 3.9577 | 3.8823 | 14 | **1.7422** |

## Best Lasso from Alpha Sweep (`np.logspace(-3, 1, 20)`)
- **Best `alpha`:** `0.029764`
- **Test `RMSE`:** **`3.8447` MPG** (`train_rmse = 3.7597`)
- **Non-zero features kept:** **`11 / 34`** (23 eliminated to exact `0.0`)
- Saved to [`mpg_lasso.joblib`](./mpg_lasso.joblib) (reload verified)

## Charts

![Coefficient Shrinkage](./coef_shrinkage.png)

![Lasso Alpha Sweep](./lasso_alpha_sweep.png)
