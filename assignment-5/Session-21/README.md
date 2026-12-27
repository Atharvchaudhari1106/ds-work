# Session 21: Time Series (ML Forecasting for a Kirana Store)

## Overview
Simulates **731 daily kirana store sales** (`2023-01-01` to `2024-12-31`, `₹12,000` base, `+25%` weekends, `+40%` last week of October, `N(0, 800)` noise), engineers **leak-free lag and shifted 7-day rolling features** (`.shift(1).rolling(7)`), trains **`RandomForestRegressor`** and **`XGBRegressor`** on a **chronological 90-day test split**, benchmarks both against a **seasonal-naive (`lag_7`) baseline**, and evaluates all three using **custom pure-NumPy implementations** of `MAE`, `RMSE`, `MAPE`, and `SMAPE`.

## Files
- [`kirana_forecast.ipynb`](./kirana_forecast.ipynb) — Executed Jupyter notebook (clean Restart & Run All) covering all 4 tasks + forecast plot
- [`kirana_features.csv`](./kirana_features.csv) — 731 daily sales rows with engineered lag, rolling, and calendar features
- [`rf_predictions.csv`](./rf_predictions.csv) — 90-day test predictions (`date`, `actual_sales`, `seasonal_naive_pred`, `rf_pred`, `xgb_pred`)
- [`kirana_forecast.png`](./kirana_forecast.png) — 90-day forecast comparison chart (Actual vs Seasonal Naive vs RF vs XGBoost)
- [`kirana_forecast_metrics.csv`](./kirana_forecast_metrics.csv) — Custom NumPy `MAE`, `RMSE`, `MAPE_pct`, and `SMAPE_pct` for all three forecasts

## Visual Highlight (`kirana_forecast.png`)
![Kirana 90-Day Forecast Comparison](./kirana_forecast.png)

Notice how the seasonal-naive `lag_7` baseline misses the **Oct 25–31 festive surge** and then echoes a phantom spike a week later in early November, whereas `XGBoost` and `Random Forest` capture the spike and recover immediately.

## Key Results

### Dataset & Split
- **Total generated:** `731` days (`2023-01-01` to `2024-12-31`), mean `₹12,945.23`, min `₹9,406.99`, max `₹21,085.14`
- **Clean rows (after dropping initial 14 `NaN` lag rows):** `717`
- **Train (chronological):** `627` days (`2023-01-15` to `2024-10-02`)
- **Test (no shuffling):** `90` days (`2024-10-03` to `2024-12-31`)

### 90-Day Test Metrics — Custom NumPy Functions (`kirana_forecast_metrics.csv`)
| Model | MAE (₹) | RMSE (₹) | MAPE (%) | SMAPE (%) |
|---|---:|---:|---:|---:|
| **`XGBoost Regressor`** | **`892.44`** | **`1,323.09`** | **`6.54`** | **`6.60`** |
| `Random Forest Regressor` | `915.99` | `1,436.67` | `6.60` | `6.68` |
| `Seasonal Naive (lag_7)` | `1,625.41` | `2,424.67` | `11.95` | `11.65` |

`XGBoost Regressor` wins across **every metric**, cutting RMSE by **`45.4%`** compared to the `lag_7` seasonal-naive baseline (`₹1,323.09` vs `₹2,424.67`).
