# Session 2: Core ML Concepts

## Overview
This session explores core machine learning concepts — **features & labels**, **independent vs dependent variables**, **train/validation/test splitting**, **underfitting**, **overfitting**, and the **bias–variance tradeoff** — using a synthetic **Ahmedabad auto-rickshaw fare** dataset in [`core_ml_concepts.ipynb`](./core_ml_concepts.ipynb).

## Files
- [`core_ml_concepts.ipynb`](./core_ml_concepts.ipynb) — Executed Jupyter notebook covering Tasks 1–4 (cleanly run top-to-bottom with 0 warnings)
- [`degree_rmse.csv`](./degree_rmse.csv) — Train and validation RMSE for polynomial degrees 1–10
- [`bias_variance_curve.png`](./bias_variance_curve.png) — Bias–variance tradeoff plot with shaded underfitting/overfitting regions
- [`overfit_check.csv`](./overfit_check.csv) — Train, validation, and one-time held-out test RMSE for degrees `1`, `2`, and `10`

## Tasks Completed
1. **Task 1 — Dataset Generation & Splitting**: Generated 100 trips (`distance_km ∈ [1, 25]`, `fare_inr = 25 + 11 * distance_km + 0.35 * distance_km² + N(0, 25)`, `np.random.seed(42)`) and split via `train_test_split` into **60 train**, **20 validation**, and **20 test** rows. Shapes: `(60, 2)`, `(20, 2)`, `(20, 2)`.
2. **Task 2 — Polynomial Fitting (Degrees 1–10)**: Scaled `distance_km / 25` to avoid `RankWarning`, fit degrees 1–10 using `np.polyfit` on training rows only, evaluated with `np.polyval` and explicit RMSE (`np.sqrt(np.mean(...))`), and saved [`degree_rmse.csv`](./degree_rmse.csv).
3. **Task 3 — Bias–Variance Curve**: Plotted train and validation RMSE across degrees 1–10, marked the best degree (`2`, Val RMSE `23.58` INR) with a vertical line, and shaded underfitting (left) and overfitting (right) regions with `plt.axvspan`. Saved as [`bias_variance_curve.png`](./bias_variance_curve.png).
4. **Task 4 — Refit & One-Time Test Check**: Refit degrees `1`, `2`, and `10` on train + validation rows together (80 rows) and evaluated them on the **test rows (20 rows)** — touched strictly once in this task. Saved [`overfit_check.csv`](./overfit_check.csv).

## Bias–Variance Curve
![Bias-Variance Curve](./bias_variance_curve.png)

## Results Summary (`overfit_check.csv`)

| Degree | Train RMSE (INR) | Validation RMSE (INR) | Test RMSE (INR) | Regime |
|---:|---:|---:|---:|---|
| `1` | 28.7812 | 35.2607 | 26.4009 | Underfitting (High Bias) |
| **`2`** | **22.5083** | **23.5757** | **19.9349** | **Optimal Fit (Best Degree)** |
| `10` | 21.0769 | 34.7641 | 20.3286 | Overfitting (High Variance) |

## Key Takeaway
Scaling `distance_km / 25` eliminated numerical conditioning warnings across all degrees (`0` warnings). Degree `2` achieved the lowest validation RMSE (`23.58` INR) and lowest held-out test RMSE (`19.93` INR), recovering the quadratic relationship:
- Learned (unscaled): `fare_inr = 40.81 + 7.91 * d + 0.4551 * d²`
- True equation: `fare_inr = 25.00 + 11.00 * d + 0.3500 * d²`
