# Session 2: Time & Space Complexity – Basics

## Overview
This session benchmarks $O(1)$, $O(n)$, and $O(n^2)$ operations on random mobile recharge plan prices in [`recharge_plan_lab/plan_timer.py`](./recharge_plan_lab/plan_timer.py).

## Tasks Completed
1. **Task 1 — `total_price(prices)` ($O(n)$)**: Sums a list of random prices (`random.randint(19, 999)`) using a single `for` loop (without built-in `sum()`) and times $n = 1000, 2000, 4000$.
2. **Task 2 — `count_pairs(prices, target)` ($O(n^2)$)**: Counts distinct pairs adding up to `1000` with nested loops across $n = 1000, 2000, 4000$ and reports the time growth ratio vs. the previous row.
3. **Task 3 — `first_above(prices, limit)` (Best vs. Worst Case)**: Measures best case (`limit=0`, first element matches) vs. worst case (`limit=5000`, no match) on $n = 200000$ random prices to 6 decimal places.
4. **Task 4 — `plan_at(prices, index)` & Final Summary**: Adds $O(1)$ indexed lookup and prints a comparison table of $O(1)$, $O(n)$, and $O(n^2)$ on $n = 2000$ prices, with the measured output pasted as comments at the end of `plan_timer.py`.

## Sample Measured Output ($n = 2000$)

| Function | Complexity | Seconds Taken |
|---|---|---:|
| `plan_at` | $O(1)$ | `0.000001` |
| `total_price` | $O(n)$ | `0.000031` |
| `count_pairs` | $O(n^2)$ | `0.050215` |

## How to Run
```bash
python recharge_plan_lab/plan_timer.py
```
