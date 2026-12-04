# Session 7: Aggregate Functions

This folder contains the complete solutions for **Session 7 - Aggregate Functions** from the Data Science & Database coursework track (`assignment-2`).

---

## 📂 Primary Assignment Deliverables

| Deliverable | File Link | Description |
| :--- | :--- | :--- |
| **Interactive Jupyter Notebook** | [**`session_07_aggregate_functions.ipynb`**](session_07_aggregate_functions.ipynb) | Complete self-contained notebook with pre-executed code cells, DataFrame outputs, and NULL-handling explanations |
| **Assignment SQL Deliverable** | [**`tiffin_aggregates.sql`**](tiffin_aggregates.sql) | Pure aggregate SQL script with all 4 queries and saved result comments |
| **Complete SQL Script** | [**`solution.sql`**](solution.sql) | End-to-end SQL script including schema DDL, seed data, safe `UPDATE`, and aggregate queries |
| **Zero-Install Python Runner** | [**`setup_and_verify.py`**](setup_and_verify.py) | Automated verification script that builds `tiffin_orders`, executes the safe `UPDATE`, and runs `tiffin_aggregates.sql` top-to-bottom |
| **Sample SQLite Database** | [`tiffin_orders.db`](tiffin_orders.db) | Embedded SQLite database generated from the executed pipeline |

---

## 📋 Task-by-Task Solutions

### 1. Safe `UPDATE` for Late Deliveries & Order Count Comparison
> **Problem Statement:** Update `tiffin_orders` so `rating` becomes `NULL` for every order with `delivery_minutes` above 60, since late customers skip rating. Run a `SELECT` with the same `WHERE` before the `UPDATE`, and ensure the `UPDATE` has a `WHERE` clause. Then create `tiffin_aggregates.sql` with a query returning `COUNT(*)` as `total_orders` and `COUNT(rating)` as `rated_orders`, saving both numbers as comments.

```sql
-- Pre-UPDATE safety check
SELECT order_id, customer_name, meal_type, delivery_minutes, rating
FROM tiffin_orders
WHERE delivery_minutes > 60;

-- Safe UPDATE with WHERE clause
UPDATE tiffin_orders
SET rating = NULL
WHERE delivery_minutes > 60;

-- Query 1 in tiffin_aggregates.sql
SELECT
    COUNT(*) AS total_orders,
    COUNT(rating) AS rated_orders
FROM tiffin_orders;
```

**Output:** `total_orders = 12`, `rated_orders = 9`

---

### 2. Overall KPI Query Across All Orders
> **Problem Statement:** Add one KPI query to `tiffin_aggregates.sql` returning `SUM(quantity * price_inr)` as `revenue_inr`, `ROUND(AVG(price_inr), 2)` as `avg_price_inr`, `MIN(delivery_minutes)` as `fastest_min`, and `MAX(delivery_minutes)` as `slowest_min`, and save the single result row as a comment.

```sql
SELECT
    SUM(quantity * price_inr) AS revenue_inr,
    ROUND(AVG(price_inr), 2) AS avg_price_inr,
    MIN(delivery_minutes) AS fastest_min,
    MAX(delivery_minutes) AS slowest_min
FROM tiffin_orders;
```

**Output:**

| revenue_inr | avg_price_inr | fastest_min | slowest_min |
| :---: | :---: | :---: | :---: |
| 3715.0 | 175.42 | 25 | 72 |

---

### 3. NULL Handling Query (`AVG` vs `COALESCE` & `unrated_orders`)
> **Problem Statement:** Add a NULL handling query returning `avg_rating` (`ROUND(AVG(rating), 2)`), `avg_rating_null_as_zero` (`ROUND(AVG(COALESCE(rating, 0)), 2)`), and `unrated_orders` (orders where `rating IS NULL`), and confirm `unrated_orders` equals `total_orders - rated_orders`.

```sql
SELECT
    ROUND(AVG(rating), 2) AS avg_rating,
    ROUND(AVG(COALESCE(rating, 0)), 2) AS avg_rating_null_as_zero,
    COUNT(*) - COUNT(rating) AS unrated_orders
FROM tiffin_orders;
```

**Output:**

| avg_rating | avg_rating_null_as_zero | unrated_orders |
| :---: | :---: | :---: |
| 4.5 | 3.38 | 3 |

*Confirmed:* `unrated_orders` ($3$) = `total_orders` ($12$) $-$ `rated_orders` ($9$). Because `AVG(rating)` ignores `NULL`s while `COALESCE(rating, 0)` turns them into `0`, treating missing ratings as zero artificially drags the average down from `4.50` to `3.38`.

---

### 4. Business Report: Jain Meals Ordered in February 2026 Only
> **Problem Statement:** Finish `tiffin_aggregates.sql` with a business report for Jain meals ordered in February 2026 only: total orders, revenue, average rating, and slowest delivery, using `WHERE` with `BETWEEN`, clear aliases on every column, and **no `GROUP BY`**.

```sql
SELECT
    COUNT(*) AS jain_total_orders,
    SUM(quantity * price_inr) AS jain_revenue_inr,
    ROUND(AVG(rating), 2) AS jain_avg_rating,
    MAX(delivery_minutes) AS jain_slowest_min
FROM tiffin_orders
WHERE meal_type = 'Jain'
  AND order_date BETWEEN '2026-02-01' AND '2026-02-28';
```

**Output:**

| jain_total_orders | jain_revenue_inr | jain_avg_rating | jain_slowest_min |
| :---: | :---: | :---: | :---: |
| 4 | 1460.0 | 4.7 | 68 |

---

## 🚀 How to Run & Verify

```powershell
python assignment-2/session-07-aggregate-functions/setup_and_verify.py
```
