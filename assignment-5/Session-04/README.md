# Session 4: Data Preprocessing (Part 2: Scaling, Selection, Outliers)

## Overview
Building directly on [`../Session-03/`](../Session-03/) (`bike_prep_train.csv` and `bike_prep_test.csv`), this session covers **outlier detection & capping (`IQR`, `Z-score`)**, **feature scaling (`StandardScaler`, `MinMaxScaler`)**, **3-way feature selection** (correlation, `RFE`, and `RandomForestRegressor.feature_importances_`), and exporting a reusable `Pipeline` (`joblib`).

## Files
- [`bike_scaling_selection.ipynb`](./bike_scaling_selection.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`bike_capped_train.csv`](./bike_capped_train.csv) / [`bike_capped_test.csv`](./bike_capped_test.csv) — Train (`320 × 17`) and test (`80 × 17`) splits with `km_driven` capped at training IQR fences
- [`scaling_compare.png`](./scaling_compare.png) — 2×3 histogram grid comparing raw, `StandardScaler`, and `MinMaxScaler` distributions
- [`selected_features.csv`](./selected_features.csv) — Feature selection comparison table across all 14 features and 3 methods
- [`bike_ready_train.csv`](./bike_ready_train.csv) / [`bike_ready_test.csv`](./bike_ready_test.csv) — Transformed **5-column** matrices ready for modeling
- [`bike_prep_pipeline.joblib`](./bike_prep_pipeline.joblib) — Serialized `Pipeline(StandardScaler → RFE(LinearRegression(), 5))`

## Tasks Completed
1. **Task 3 — Outlier Detection & IQR Capping**: Computed training IQR fences (`Q1 = 26,248.8`, `Q3 = 64,219.5`, `IQR = 37,970.8`, upper fence = **`121,175.6`** km) and training Z-score stats (`mean = 52,312.7`, `std = 51,488.8`). Both `1.5 × IQR` and `|z| > 3` detected **`8` outliers** (all 8 in train, `0` in test). Capped `km_driven` max from **`389,445.0`** down to **`121,175.6`**.
2. **Task 4 — Feature Scaling (`scaling_compare.png`)**: Scaled `km_driven` and `age_years` with `StandardScaler` and `MinMaxScaler` (fitted on training rows only), printed mean/std/min/max for both splits, and plotted the 2×3 histogram grid.
3. **Task 1 — 3-Way Feature Selection (`selected_features.csv`)**: Compared `|corr| > 0.1` (`8` kept), `RFE(LinearRegression(), 5)` (`5` kept), and `RandomForestRegressor(n_estimators=100, random_state=42).feature_importances_` (`5` kept — forest used **strictly** to read `feature_importances_`).
4. **Task 2 — Unified `Pipeline` & `joblib` Export**: Fitted `Pipeline([('scaler', StandardScaler()), ('rfe', RFE(LinearRegression(), n_features_to_select=5))])` on capped training rows, saved `bike_ready_train.csv` (`320 × 5`), `bike_ready_test.csv` (`80 × 5`), and `bike_prep_pipeline.joblib` (reload verification passed).

## Scaling Comparison
![Scaling Comparison](./scaling_compare.png)

## Feature Selection Highlights (`selected_features.csv`)

| Feature | `|corr|` | `|corr| > 0.1` | `RFE` Top 5 | RF Importance | RF Top 5 | Votes |
|---|---:|:---:|:---:|---:|:---:|---:|
| `brand_Royal Enfield` | 0.6403 | ✅ | ✅ | 0.4096 | ✅ | **3/3** |
| `age_years` | 0.5557 | ✅ | ✅ | 0.2526 | ✅ | **3/3** |
| `km_driven` | 0.4908 | ✅ | ✅ | 0.1845 | ✅ | **3/3** |
| `condition_grade` | 0.2032 | ✅ | ✅ | 0.0874 | ✅ | **3/3** |
| `fuel_Electric` | 0.2065 | ✅ | — | 0.0135 | ✅ | 2/3 |
| `fuel_Petrol` | 0.2065 | ✅ | ✅ | 0.0126 | — | 2/3 |

## Ready-to-Model Outputs
- `bike_ready_train.csv`: `(320, 5)`, `0` NaNs
- `bike_ready_test.csv`: `(80, 5)`, `0` NaNs (verified **5 columns**: `['km_driven', 'age_years', 'condition_grade', 'brand_Royal Enfield', 'fuel_Petrol']`)
