# Session 3: Understanding Python Data Structures Internally

## Overview
This session benchmarks the internal performance differences between Python `list`, `set`, and `dict` operations in [`recharge_plan_lab/membership_test.py`](./recharge_plan_lab/membership_test.py).

## Tasks Completed
1. **Task 1 — List Membership (`in`)**: Built 50,000 subscriber codes (`SUB00001`–`SUB50000`) and timed 1,000 membership checks (500 present, 500 missing from `SUB90001` onward).
2. **Task 2 — Set Membership (`in`)**: Built `set(subscriber_list)` once outside the timed section, timed the same 1,000 checks, and reported the speedup (`4982.8x` faster in the initial run).
3. **Task 3 — Dictionary (`dict.get()`) vs. Tuple List**: Mapped each subscriber code to a plan price and compared 1,000 `dict.get()` lookups against linear scans over a list of `(code, price)` tuples.
4. **Task 4 — `append()` vs. `insert(0, item)` & Summary Table**: Timed 20,000 `append()` calls vs. 20,000 `insert(0, item)` calls and pasted the summary table as comments at the end of `membership_test.py`.

## Sample Measured Summary

| Operation | Workload | Seconds |
|---|---|---:|
| List membership (`in`) | 1,000 lookups | `0.227715` |
| Set membership (`in`) | 1,000 lookups | `0.000046` |
| Dictionary lookup (`dict.get`) | 1,000 lookups | `0.000059` |
| Tuple-list lookup (`for` loop) | 1,000 lookups | `0.651954` |
| List `append()` | 20,000 inserts | `0.000420` |
| List `insert(0, item)` at front | 20,000 inserts | `0.031203` |

## How to Run
```bash
python recharge_plan_lab/membership_test.py
```
