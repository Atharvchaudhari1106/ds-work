# Session 20: Time Series Analysis - Intro

## Overview
Using the classic **144-month airline passengers** dataset (`flights`, Jan 1949 – Dec 1960), this session covers **5-row multiplicative seasonal decomposition** (including trend YoY % change), **quarterly resampling**, **rolling mean vs EWM smoothing**, **Augmented Dickey-Fuller (ADF) stationarity testing**, and 24-month **`AR(2)`, `MA(2)`, `ARMA(1,1)`, and `ARIMA(1,1,1)`** forecasting using pure `statsmodels` (no auto-ARIMA).

## Files
- [`flights_timeseries.ipynb`](./flights_timeseries.ipynb) — Executed Jupyter notebook covering all 4 tasks with embedded plots
- [`flights.csv`](./flights.csv) — Local offline fallback copy of seaborn's `flights` dataset (`144 × 3`)
- [`flights_decomposition.png`](./flights_decomposition.png) — 5-row multiplicative decomposition (Observed, Trend, Seasonal, Residual, Trend 12-month % change)
- [`flights_quarterly.csv`](./flights_quarterly.csv) — Quarterly passenger totals (`resample('QS').sum()`, `48` quarters)
- [`flights_smoothing.png`](./flights_smoothing.png) — Monthly series with 12-month rolling mean and `ewm(span=12).mean()`
- [`adf_results.csv`](./adf_results.csv) — ADF statistic, p-value, and stationarity flag (`p < 0.05`) across 4 series versions
- [`arima_compare.csv`](./arima_compare.csv) — 24-month test RMSE (in passengers) for `AR(2)`, `MA(2)`, `ARMA(1,1)`, and `ARIMA(1,1,1)`
- [`flights_forecasts.png`](./flights_forecasts.png) — Visual comparison of all four 24-month forecasts vs actual test data

## Visual Highlights

### 5-Row Multiplicative Decomposition (`flights_decomposition.png`)
![Flights Decomposition](./flights_decomposition.png)

### Rolling Mean vs EWM Smoothing (`flights_smoothing.png`)
![Flights Smoothing](./flights_smoothing.png)

### 24-Month Forecast Comparison (`flights_forecasts.png`)
![Flights Forecasts](./flights_forecasts.png)

## Key Results

### Task 1 — Decomposition & YoY Trend Growth
- Series: `144` monthly observations (`1949-01` to `1960-12`, `freq='MS'`, min `104`, max `622`)
- Trend 12-month % change: **mean `13.00%`** | min `3.35%` | max `21.86%`

### Task 3 — Augmented Dickey-Fuller Stationarity Test (`adf_results.csv`)
| Series | ADF Statistic | p-value | Stationary (`p < 0.05`) |
|---|---:|---:|:---:|
| `raw` | `0.815369` | `0.991880` | ❌ |
| `log` | `-1.717017` | `0.422367` | ❌ |
| `log_diff` | `-2.717131` | `0.071121` | ❌ |
| **`log_diff_seasonal_12`** | **`-4.443325`** | **`0.000249`** | **✅** |

First stationary version: **`log_diff_seasonal_12`** (both first difference and 12-month seasonal difference applied to `np.log(passengers)`).

### Task 4 — 24-Month Forecast RMSE (`arima_compare.csv`)
Train: first `120` months (`1949-01` to `1958-12`) | Test: final `24` months (`1959-01` to `1960-12`).

| Model | Order | Input Series | Test RMSE (passengers) |
|---|---|---|---:|
| **`MA(2)`** | `(0, 0, 2)` | `log_diff` | **`78.7054`** |
| `ARMA(1,1)` | `(1, 0, 1)` | `log_diff` | `89.2220` |
| `AR(2)` | `(2, 0, 0)` | `log_diff` | `91.6820` |
| `ARIMA(1,1,1)` | `(1, 1, 1)` | `log` | `126.1565` |

> **Why `ARIMA(1,1,1)` stayed flat:** In `statsmodels`, `ARIMA(..., order=(1,1,1))` on the `log` series defaults to `trend='n'` (no drift), whereas fitting `ARMA(1,1)` on `log_diff` defaults to `trend='c'` (constant drift = mean monthly log growth). Non-seasonal models also miss the sharp summer peaks, motivating seasonal `SARIMA` next.
