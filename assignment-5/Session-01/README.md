# Session 1: Introduction to Machine Learning

## Overview
This session introduces machine learning vs traditional rule-based programming using a synthetic **college-fest attendance** dataset (`300` registrations) — implemented **strictly without `scikit-learn`** (pure Python, NumPy, and Pandas).

## Files
- [`ml_intro_fest.ipynb`](./ml_intro_fest.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`fest_registrations.csv`](./fest_registrations.csv) — Synthetic dataset (`300 × 3`: `reg_days_before`, `hostel_distance_km`, `attended`)
- [`fest_pipeline.py`](./fest_pipeline.py) — Modular pipeline (`load_data`, `preprocess`, `train`, `evaluate`, `save_model`) and `ThresholdModel`
- [`fest_model.json`](./fest_model.json) — Saved best `ThresholdModel` parameters and evaluation metrics
- [`predict_attendance.py`](./predict_attendance.py) — Loads `fest_model.json` and predicts attendance for 3 sample students

## Tasks Completed
1. **Task 3 — Dataset Generation (`fest_registrations.csv`)**: Generated 300 registrations (`np.random.seed(42)`): `reg_days_before` (`0`–`30`), `hostel_distance_km` (`0.5`–`15.0`), and `attended` (`68.8%` for `<= 6 km` vs `29.3%` for `> 6 km`; `44.0%` overall).
2. **Task 4 — Hand-Coded Rule (`predict_rule`)**: Predicts `attended = 1` if `hostel_distance_km < 5`. Accuracy across all 300 rows: **`0.6800` (`204/300`)**, with 5 misclassified examples printed.
3. **Task 1 — `ThresholdModel` (No `scikit-learn`)**: Searches 100 `np.linspace` cut-offs in both directions (`<=` and `>`), trained on the first **210 rows** and evaluated on the last **90 rows** alongside the hand-coded rule.
4. **Task 2 — Modular Pipeline & Inference**: Organized the workflow in [`fest_pipeline.py`](./fest_pipeline.py), exported [`fest_model.json`](./fest_model.json), and ran [`predict_attendance.py`](./predict_attendance.py) on `(2 km, 3 days)`, `(7 km, 10 days)`, and `(12 km, 25 days)`.

## Accuracy Comparison (First 210 Train / Last 90 Test)

| Model | Learned / Fixed Rule | Train Acc (210) | Test Acc (90) |
|---|---|---:|---:|
| **`ThresholdModel (hostel_distance_km)`** | `hostel_distance_km <= 6.7768` | **0.6905** | **0.6889** (`62/90`) |
| `ThresholdModel (reg_days_before)` | `reg_days_before > 25.1515` | 0.5762 | 0.6000 (`54/90`) |
| Hand-coded rule | `hostel_distance_km < 5.0000` | 0.6571 | 0.7333 (`66/90`) |

> **Note on sampling variance:** `ThresholdModel (hostel_distance_km)` outperforms the hand-coded rule on the 210-row training set (`0.6905` vs `0.6571`), while the fixed `< 5 km` rule scores slightly higher on the 90-row test slice (`0.7333` vs `0.6889`). On all 300 rows combined, the rule scores `0.6800`.

## Sample Predictions (`predict_attendance.py`)
Loaded model: `if hostel_distance_km <= 6.7768 → 1 else 0`

| Student | Distance | Registered Before | Prediction |
|---|---:|---:|---|
| Student 1 | `2 km` | `3 days` | **`1` (Will Attend)** |
| Student 2 | `7 km` | `10 days` | **`0` (Likely Skip)** |
| Student 3 | `12 km` | `25 days` | **`0` (Likely Skip)** |

## How to Run
```bash
python fest_pipeline.py
python predict_attendance.py
```
