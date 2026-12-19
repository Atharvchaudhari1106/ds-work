# Session 5: List Patterns – Common Problems

## Overview
This session extends the Tiffin Order Book in [`tiffin_order_book.py`](./tiffin_order_book.py) with three foundational list-processing algorithms implemented manually using loops.

## Tasks Completed
1. **Task 1 — `highest_and_lowest(orders)`**: Finds both the highest- and lowest-amount orders in a single `for` loop (keeping the first order on ties, tested with two ₹220 orders) without built-in extrema or sorting helpers.
2. **Task 2 — `reverse_orders(orders)`**: Builds and returns a new reversed list (latest order first) with a loop without mutating the original list and without built-in reversal helpers or `[::-1]`.
3. **Task 3 — `remove_duplicate_customers(orders)`**: Keeps only the first order per customer in original order by checking a `seen_customers` list with a loop (no `set()` or `dict`), tested on 10 orders where `Meena` appears twice and `Hetal` appears three times.
4. **Task 4 — Menu Options & Verification**: Added menu options `6`, `7`, and `8`, ran all three functions on the 10-order dataset (plus a 9-order reversal check), and pasted the observed outputs as comments at the end of `tiffin_order_book.py`.

## How to Run
```bash
python tiffin_order_book.py
```
