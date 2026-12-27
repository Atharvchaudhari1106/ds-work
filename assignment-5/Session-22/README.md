# Session 22: End-to-End Case Study — NBFC Loan Default Prediction

## Overview
An end-to-end binary classification case study on **5,000 synthetic NBFC loan applicants** (`10.48%` default rate) with injected real-world data issues (**8% missing `credit_score`** and **50 extreme high incomes**). Covers median imputation, IQR outlier capping, leak-free `ColumnTransformer` preprocessing, `LogisticRegression` vs `RandomForestClassifier`, ROC-AUC plotting, top-5 risk-factor extraction, `imblearn.pipeline.Pipeline(SMOTE, RandomForest)` tuned via `GridSearchCV(cv=StratifiedKFold(5), scoring='roc_auc')`, and saving the winning model as `nbfc_final_model.joblib`.

> **Note:** The course card header mentions *IBM HR Analytics Attrition*, while all 4 assigned tasks specify this **NBFC Loan Default Prediction** case study (`nbfc_loan_case_study.ipynb`).

## Files
- [`nbfc_loan_case_study.ipynb`](./nbfc_loan_case_study.ipynb) — Executed Jupyter notebook covering all 4 tasks + embedded ROC chart
- [`nbfc_loans_raw.csv`](./nbfc_loans_raw.csv) — Raw generated dataset (`5,000 × 9`, `400` missing `credit_score`, `50` extreme incomes)
- [`nbfc_train_test.npz`](./nbfc_train_test.npz) — Leak-free preprocessed `X_train`, `X_test`, `y_train`, `y_test` arrays (`80/20` stratified)
- [`nbfc_roc.png`](./nbfc_roc.png) — Test ROC curves with ROC-AUC for `LogisticRegression` vs `RandomForestClassifier`
- [`top_risk_factors.csv`](./top_risk_factors.csv) — Top 5 Random Forest features by importance
- [`nbfc_final_model.joblib`](./nbfc_final_model.joblib) — Saved best overall model (**`LogisticRegression(max_iter=1000)`**, test ROC-AUC **`0.8493`**)

## Visual Highlight (`nbfc_roc.png`)
![NBFC ROC Curves](./nbfc_roc.png)

## Key Results

### Data Preparation (Tasks 1 & 2)
- **Raw dataset:** `5,000 × 9` | default rate **`10.48%`** (`524 / 5,000`) | `credit_score` missing = **`400`** (`8.0%`)
- **Imputation:** `credit_score` filled with median **`674.0`**
- **IQR capping (`monthly_income_inr`):** fences `[-15,920.00, 121,440.00]` → `201` high incomes capped to `₹121,440.00`
- **Split & Transform:** `X_train (4000, 10)` (`10.47%` default) | `X_test (1000, 10)` (`10.50%` default), `ColumnTransformer` fitted on training rows only

### Top 5 Risk Factors (`top_risk_factors.csv`)
| Rank | Feature | Importance |
|---:|---|---:|
| 1 | `num__credit_score` | `0.2601` |
| 2 | `num__loan_amount_inr` | `0.1809` |
| 3 | `num__monthly_income_inr` | `0.1759` |
| 4 | `num__age` | `0.1377` |
| 5 | `num__existing_emis` | `0.0873` |

### Model Comparison — Test ROC-AUC (Tasks 3 & 4)
| Model | Test ROC-AUC | Saved as Final? |
|---|---:|:---:|
| **`LogisticRegression(max_iter=1000)`** | **`0.8493`** | **✅** |
| `SMOTE + RF (GridSearchCV: {'rf__max_depth': 6, 'rf__n_estimators': 200})` | `0.8169` | — |
| `RandomForestClassifier(n_estimators=200, random_state=42)` | `0.8147` | — |

Tuned `SMOTE + RF` CV ROC-AUC: **`0.8101`** (slightly improving over default RF on the test set). Overall best model **`LogisticRegression(max_iter=1000)`** saved to `nbfc_final_model.joblib` and verified on reload (`0.8493`).
