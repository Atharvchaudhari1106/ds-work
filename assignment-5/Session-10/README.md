# Session 10: Classification Algorithms (Part 1: Introduction + Logistic Regression)

## Overview
This session covers **binary and multi-class Logistic Regression**, **log-odds & odds ratios**, **manual sigmoid verification**, **threshold decision boundaries**, and **calibrated probability outputs** on a synthetic coaching-class dataset (`400` students) in [`coaching_logistic.ipynb`](./coaching_logistic.ipynb).

## Files
- [`coaching_logistic.ipynb`](./coaching_logistic.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`coaching_results.csv`](./coaching_results.csv) — Synthetic dataset (`400 × 4`: `study_hours`, `attendance_pct`, `previous_mock_score`, `passed`)
- [`odds_table.csv`](./odds_table.csv) — Intercept, log-odds coefficients, and odds ratios (`np.exp(coef)`)
- [`sigmoid_curve.png`](./sigmoid_curve.png) — 1D sigmoid S-curve with `0.3`, `0.5`, and `0.7` threshold crossings
- [`band_model.joblib`](./band_model.joblib) — Saved 3-class `result_band` `LogisticRegression` model

## Key Results
- **Dataset (`np.random.seed(42)`):** `400` students, pass rate **`55.75%`** (`223/400`)
- **Binary `LogisticRegression` (`75/25`, stratified):** Test accuracy = **`0.8200` (`82/100`)**

| Term | Log-Odds Coefficient | Odds Ratio `exp(coef)` |
|---|---:|---:|
| `intercept` | -13.3798 | 0.0000 |
| `study_hours` | +0.1698 | **1.1851** |
| `attendance_pct` | +0.0914 | **1.0957** |
| `previous_mock_score` | +0.0901 | **1.0943** |

- **Sigmoid Verification (`study_hours` only):** `np.allclose(manual, predict_proba)` = **`True`** (`max diff = 0.00e+00`)
  - `p = 0.3` → **`2.76 hrs/week`** | `p = 0.5` → **`12.03 hrs/week`** | `p = 0.7` → **`21.30 hrs/week`**
- **Multi-class `result_band` (`Fail`: `177`, `Pass`: `122`, `Distinction`: `101`):**
  - Test accuracy = **`0.8600` (`86/100`)** | `classes_` = `['Distinction', 'Fail', 'Pass']`
  - Invented students: `(4, 55, 38) → Fail (97.15%)` | `(16, 80, 64) → Pass (75.61%)` | `(26, 95, 86) → Distinction (99.09%)`

## Sigmoid Curve
![Sigmoid Curve](./sigmoid_curve.png)
