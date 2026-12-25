# Session 12: Classification Algorithms (Part 3: Decision Trees)

## Overview
Using Seaborn's `penguins` dataset (`333` clean rows, one-hot encoded `island` and `sex`), this session explores **unpruned vs pruned Decision Trees**, **interpretable tree visualization & rules (`plot_tree`, `export_text`)**, **`gini` vs `entropy` across depths `1`–`6`**, and **Gini feature importances**.

## Files
- [`penguin_tree.ipynb`](./penguin_tree.ipynb) — Executed Jupyter notebook covering all 4 tasks
- [`penguin_tree.png`](./penguin_tree.png) — `max_depth=3` decision tree (`figsize=(16, 8)`)
- [`gini_vs_entropy.csv`](./gini_vs_entropy.csv) — Train & test accuracy for all 12 trees (`2 criteria × 6 depths`)
- [`gini_vs_entropy.png`](./gini_vs_entropy.png) — Test accuracy comparison curve (`gini` vs `entropy`)
- [`tree_importance.png`](./tree_importance.png) — Horizontal bar chart of pruned tree `feature_importances_`
- [`penguin_tree.joblib`](./penguin_tree.joblib) — Saved pruned `DecisionTreeClassifier(max_depth=4, min_samples_leaf=5)`

## Key Results (`75/25`, stratified, `random_state=42`)

| Model | Depth | Leaves | Train Acc | Test Acc |
|---|---:|---:|---:|---:|
| Unlimited (`gini`) | 5 | 12 | 1.0000 | 0.9286 (`78/84`) |
| `max_depth=3` (`gini`) | 3 | 7 | 0.9799 | **0.9643 (`81/84`)** |
| **Pruned (`max_depth=4, min_samples_leaf=5`)** | **4** | **7** | — | **0.9524 (`80/84`)** |

- **Gini vs Entropy peaks:** `gini` peaks at `max_depth=4` (**`0.9762`**); `entropy` peaks at `max_depth=3` (**`0.9762`**).
- **Top pruned feature importances:** `flipper_length_mm` (**`0.5581`**), `bill_length_mm` (**`0.3682`**), `island_Biscoe` (**`0.0593`**), `body_mass_g` (`0.0126`), `bill_depth_mm` (`0.0018`).

## Charts

![Penguin Decision Tree](./penguin_tree.png)

![Gini vs Entropy](./gini_vs_entropy.png)

![Tree Feature Importances](./tree_importance.png)
