# Session 3: Data Preprocessing (Part 1: Missing Values & Encoding)

## Overview
This session covers practical preprocessing for a mixed-type dataset of **400 used two-wheeler listings** in [`bike_preprocessing.ipynb`](./bike_preprocessing.ipynb): missing-value imputation (drop vs impute), categorical encoding (ordinal, one-hot, and label encoding), and unifying everything inside a single leak-free scikit-learn `ColumnTransformer`.

## Files
- [`bike_preprocessing.ipynb`](./bike_preprocessing.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`bike_listings_raw.csv`](./bike_listings_raw.csv) — Raw synthetic dataset (`400 × 7`, 8 outliers `km_driven > 250,000`, injected missing values)
- [`bike_encoded_train.csv`](./bike_encoded_train.csv) — Imputed and encoded training split (`320 × 17`)
- [`bike_prep_train.csv`](./bike_prep_train.csv) — Unified `ColumnTransformer` output for training split (`320 × 17`, `0` NaNs)
- [`bike_prep_test.csv`](./bike_prep_test.csv) — Unified `ColumnTransformer` output for test split (`80 × 17`, `0` NaNs)

## Tasks Completed
1. **Task 4 — Data Generation (`bike_listings_raw.csv`)**: Generated 400 used two-wheeler listings (`np.random.seed(42)`) across 5 brands (`Honda`, `Hero`, `Bajaj`, `TVS`, `Royal Enfield`), 2 fuels (`Petrol`, `Electric`), 4 Gujarat cities (`Ahmedabad`, `Surat`, `Vadodara`, `Rajkot`), 4 condition grades (`Poor`, `Fair`, `Good`, `Excellent`), `age_years` (`1`–`12`), `km_driven`, and `price_inr`. Injected 8 listings with `km_driven > 250,000` and missing values: `km_driven` (`32` / `8.0%`), `age_years` (`20` / `5.0%`), `condition_grade` (`40` / `10.0%`), and `brand` (`16` / `4.0%`).
2. **Task 1 — 80/20 Split & `SimpleImputer`**: Split 80/20 (`random_state=42`) into **320 train** / **80 test** rows. Fitted `SimpleImputer` on training rows only: `median` for `km_driven` (`42,525.0` vs mean `53,142.1`), `mean` for `age_years` (`6.41`), `most_frequent` for `brand` (`Honda`), and constant `'Unknown'` for `condition_grade`. `train_raw.dropna()` left **247** rows vs **320** imputed rows (**73 rows / 22.8% lost**).
3. **Task 2 — Categorical Encoding & `price_band`**: Encoded `condition_grade` with `OrdinalEncoder` (`['Unknown', 'Poor', 'Fair', 'Good', 'Excellent']`), and `brand`, `fuel`, `city` with `OneHotEncoder(handle_unknown='ignore')`. Created 3-class `price_band` with `pd.qcut` (bin edges `[12300.00, 37866.67, 59400.00, 171700.00]`), encoded with `LabelEncoder` (`classes_`: `['High', 'Low', 'Medium']`), and saved [`bike_encoded_train.csv`](./bike_encoded_train.csv).
4. **Task 3 — Unified `ColumnTransformer`**: Combined all imputers and encoders into one `ColumnTransformer`, fitted strictly on training rows, transformed both splits (preserving `price_inr`, `price_band`, and `price_band_encoded`), saved [`bike_prep_train.csv`](./bike_prep_train.csv) and [`bike_prep_test.csv`](./bike_prep_test.csv), and verified `0` missing values in both files after re-reading from disk.

## Key Summary Table

| Metric | Value |
|---|---|
| Raw dataset shape | `(400, 7)` |
| Outliers (`km_driven > 250,000`) | `8` |
| `train_raw.dropna()` rows remaining | `247 / 320` (`73` lost, `22.8%`) |
| `km_driven` train median vs mean | `42,525.0` vs `53,142.1` |
| `LabelEncoder.classes_` | `['High', 'Low', 'Medium']` |
| `bike_prep_train.csv` shape / NaNs | `(320, 17)` / `0` |
| `bike_prep_test.csv` shape / NaNs | `(80, 17)` / `0` |
