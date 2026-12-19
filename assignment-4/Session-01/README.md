# Session 1: What is DSA & Why It Matters

## Overview
This session introduces why choosing the right **data structure** and **algorithm** matters using a practical **Mobile Recharge Plan Lookup** lab ([`recharge_plan_lab/plan_lookup.py`](./recharge_plan_lab/plan_lookup.py)).

## Tasks Completed
1. **Task 1 — Full Scan (`full_scan_lookup`)**: Stored 12 sorted recharge plan prices (`[19, 29, 49, 79, 149, 199, 239, 299, 399, 599, 799, 999]`) and searched using a `for` loop, reporting 1-based position and plans checked (tested with `239` and `500`).
2. **Task 2 — Early Stop (`early_stop_lookup`)**: Leveraged ascending order to stop immediately when a plan price exceeds the target price (tested with `19`, `239`, `100`, and `2000`).
3. **Task 3 — Dictionary Lookup (`plan_validity` & `dictionary_lookup`)**: Mapped each price to its validity in days (`28`, `56`, or `84`) and retrieved validity with a single dictionary lookup (`plan_validity.get(...)`) without any loop.
4. **Task 4 — Interactive Menu & Comparison**: Added a CLI menu to choose method `1`, `2`, or `3` and appended the observed outputs for `19`, `239`, `100`, and `2000` as comments at the end of `plan_lookup.py`.

## Step Count Comparison

| Test Price | Status | Method 1: Full Scan | Method 2: Early Stop | Method 3: Dictionary Lookup |
|---:|---|---:|---:|---:|
| `19` | Found (pos 1, 28 days) | 1 | 1 | 1 |
| `239` | Found (pos 7, 28 days) | 7 | 7 | 1 |
| `100` | Not found | 12 | 5 | 1 |
| `2000` | Not found | 12 | 12 | 1 |
| `500` | Not found | 12 | — | — |

## How to Run
```bash
python recharge_plan_lab/plan_lookup.py
```
