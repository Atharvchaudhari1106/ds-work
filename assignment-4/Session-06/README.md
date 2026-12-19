# Session 6: Two Pointer Technique

## Overview
This session applies the two-pointer technique across three sorted-list problems for PG room rents in [`pg_rent_pairs.py`](./pg_rent_pairs.py).

## Tasks Completed
1. **Task 1 — `find_rent_pair(rents, budget)`**: Opposite-ends two pointers over 10 sorted PG rents (₹4500–₹15000) without nested loops; tested with a matching pair (`15200`), no match (`10000`), and cheapest + costliest (`19500`).
2. **Task 2 — `remove_duplicate_rents(rents)`**: In-place slow/fast pointer deduplication returning unique count; tested on 12 rents where `₹6000` appears 3 times and `₹9500` twice.
3. **Task 3 — `merge_rents(list_a, list_b)`**: Two-list pointer merge without `sorted()` or `sort()`; tested on lists of 6 and 4 rents and with one empty list.
4. **Task 4 — Menu & Verification**: Interactive menu accepting comma-separated rent lists (`split(',')` + `int()`), with observed outputs pasted as comments at the end of `pg_rent_pairs.py`.

## How to Run
```bash
python pg_rent_pairs.py
```
