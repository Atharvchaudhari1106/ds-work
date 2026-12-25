# Session 11: Classification Algorithms (Part 2: KNN + Naive Bayes)

## Overview
This session explores **K-Nearest Neighbors (`euclidean` vs `manhattan`)**, validation-based `k` selection, **`GaussianNB` and `MultinomialNB`** on `load_digits()` pixels (respecting `MultinomialNB`'s non-negativity constraint), and **`CountVectorizer` + `MultinomialNB`** text classification on `20 Newsgroups` (`sci.space` vs `rec.autos`).

## Files
- [`knn_nb_digits.ipynb`](./knn_nb_digits.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`knn_errors.png`](./knn_errors.png) — 2×5 gallery of 10 misclassified handwritten test digits (`k=5`, scaled)
- [`k_vs_accuracy.png`](./k_vs_accuracy.png) — Validation accuracy vs `k` (`1`–`20`) for `euclidean` and `manhattan`
- [`digit_model_compare.csv`](./digit_model_compare.csv) — Train/test accuracy and `time.perf_counter()` fit+predict time

## Digits Benchmark (`digit_model_compare.csv`)

| Model | Train Accuracy | Test Accuracy | Fit + Predict Time (s) |
|---|---:|---:|---:|
| `GaussianNB (unscaled)` | 0.84707 | 0.82889 | **0.00371** |
| `MultinomialNB (unscaled)` | 0.90720 | 0.88222 | **0.00212** |
| **`Best KNN (euclidean, k=5, scaled)`** | **0.98441** | **0.96444** | 0.03600 |

- **Validation best pair:** `(euclidean, k=5)` → validation accuracy **`0.9704`**, test accuracy (evaluated once) **`0.9644` (`434/450`)**.

## `20 Newsgroups` Text Classification (`sci.space` vs `rec.autos`)
- **Train docs:** `1,187` | **Test docs:** `790` | **Vocabulary:** `17,236` tokens
- **Test accuracy (`CountVectorizer(stop_words='english') + MultinomialNB`):** **`0.9215`**
- **Custom sentences:**
  1. `[sci.space | 100.0%]` *"NASA plans to launch a new lunar rover to study craters near the south pole of the Moon."*
  2. `[rec.autos | 100.0%]` *"My turbocharged hatchback needs a brake pad replacement and an engine oil change before the highway trip."*
  3. `[sci.space | 59.6%]` *"Engineers are testing lightweight electric motors and regenerative braking for future autonomous vehicles."* *(interesting domain-shift example: modern EV terminology like "engineers", "autonomous", "testing" leans slightly toward `sci.space` in the 1993 Usenet corpus!)*

## Charts

![KNN Misclassified Digits](./knn_errors.png)

![k vs Validation Accuracy](./k_vs_accuracy.png)
