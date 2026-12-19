# Session 4: Lists – Fundamentals

## Overview
This session covers Python list fundamentals—indexing, slicing, `append()`, `insert()`, in-place updates, `pop()`, and `remove()` without `try/except`—implemented in [`tiffin_order_book.py`](./tiffin_order_book.py).

## Tasks Completed
1. **Task 1 — Initial Orders & Slicing**: Created 8 nested `[customer, thali type, amount]` orders, printed them numbered from `1` with a `for` loop, and displayed `orders[:3]`, `orders[-2:]`, and `orders[::2]`.
2. **Task 2 — Append, Insert & Update**: Added menu options to `append()` an order at the end, `insert()` at a 1-based user position (`1` to `len(orders) + 1`), and update an order's amount by customer name.
3. **Task 3 — Delete by Position (`pop`) & Name (`remove`)**: Added deletion by 1-based position and by customer name, validating via range check / `for` loop without `try/except` and printing `'Order not found'` when missing.
4. **Task 4 — Exit & Verification Run**: Added option `0` to exit, ran the required sequence (`add Hetal` -> `insert Jignesh at pos 2` -> `update Meena to ₹150` -> `delete pos 1` -> `delete 'Zoya'`), and pasted the final `orders` list as comments at the end of `tiffin_order_book.py`.

## How to Run
```bash
python tiffin_order_book.py
```
