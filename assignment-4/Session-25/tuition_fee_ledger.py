"""Tuition Fee Ledger (Session 25: Prefix Sum Pattern).

Implements:
1. 30-day fee ledger (seed 21, ₹500..₹5000) & 1-loop prefix sum list
2. range_total(prefix, first_day, last_day) — O(1) 1-based inclusive range query
3. 20,000-day / 5,000-range benchmark comparing loop vs. prefix sum
4. count_ranges_with_total(daily_fees, target) — subarray sum equals target via dict
"""

import random
import sys
import time

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def build_prefix(daily_fees: list[int]) -> list[int]:
    """Task 1: Build prefix list where prefix[0] == 0 and prefix[i] = sum of first i days."""
    prefix = [0]
    for fee in daily_fees:
        prefix.append(prefix[-1] + fee)
    return prefix


def range_total(prefix: list[int], first_day: int, last_day: int) -> int | None:
    """Task 2: Return inclusive 1-based total for [first_day..last_day] via one subtraction."""
    num_days = len(prefix) - 1
    if first_day < 1 or last_day > num_days or first_day > last_day:
        print("Invalid range")
        return None
    return prefix[last_day] - prefix[first_day - 1]


def count_ranges_with_total(daily_fees: list[int], target: int) -> int:
    """Task 4: Count contiguous day ranges summing to target using a prefix frequency dict."""
    seen: dict[int, int] = {0: 1}
    running = 0
    count = 0

    for fee in daily_fees:
        running += fee
        count += seen.get(running - target, 0)
        seen[running] = seen.get(running, 0) + 1

    return count


def main() -> None:
    """Run all Session 25 prefix-sum tasks and benchmarks."""
    # --- Task 1: 30-day ledger with random.seed(21) ---
    random.seed(21)
    daily_fees = [random.randint(500, 5000) for _ in range(30)]
    prefix = build_prefix(daily_fees)

    print("Task 1 — 30-Day Ledger (first 7 values)")
    print("daily_fees[:7]:", daily_fees[:7])
    print("prefix[:7]    :", prefix[:7])

    # --- Task 2: range_total tests ---
    print("\nTask 2 — range_total(prefix, first_day, last_day)")
    for first_day, last_day in ((1, 30), (8, 14), (15, 15), (20, 10)):
        total = range_total(prefix, first_day, last_day)
        if total is not None:
            print(f"Days {first_day} to {last_day}: ₹{total}")

    # --- Task 3: 20,000 days and 5,000 random queries benchmark ---
    large_ledger = [random.randint(500, 5000) for _ in range(20000)]
    large_prefix = build_prefix(large_ledger)

    ranges: list[tuple[int, int]] = []
    for _ in range(5000):
        a = random.randint(1, 20000)
        b = random.randint(a, 20000)
        ranges.append((a, b))

    t0 = time.perf_counter()
    loop_grand_total = 0
    for a, b in ranges:
        sub = 0
        for idx in range(a - 1, b):
            sub += large_ledger[idx]
        loop_grand_total += sub
    loop_time = time.perf_counter() - t0

    t1 = time.perf_counter()
    prefix_grand_total = 0
    for a, b in ranges:
        res = range_total(large_prefix, a, b)
        if res is not None:
            prefix_grand_total += res
    prefix_time = time.perf_counter() - t1

    print("\nTask 3 — 20,000 Days & 5,000 Range Queries Benchmark")
    print(f"Loop grand total  : {loop_grand_total} in {loop_time:.6f} seconds")
    print(f"Prefix grand total: {prefix_grand_total} in {prefix_time:.6f} seconds")
    print(f"Totals match      : {loop_grand_total == prefix_grand_total}")

    # --- Task 4: count_ranges_with_total ---
    sample_fees = [2000, 3000, 5000, 2000, 3000]
    print("\nTask 4 — count_ranges_with_total")
    print(f"Sample {sample_fees}, target=5000 -> {count_ranges_with_total(sample_fees, 5000)} ranges")
    print(f"Sample {sample_fees}, target=100  -> {count_ranges_with_total(sample_fees, 100)} ranges")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Output (python tuition_fee_ledger.py)
# ==============================================================================
# Task 1 — 30-Day Ledger (first 7 values)
# daily_fees[:7]: [1851, 3924, 3924, 2804, 4424, 2269, 4388]
# prefix[:7]    : [0, 1851, 5775, 9699, 12503, 16927, 19196]
#
# Task 2 — range_total(prefix, first_day, last_day)
# Days 1 to 30: ₹89738
# Days 8 to 14: ₹19733
# Days 15 to 15: ₹3539
# Invalid range
#
# Task 3 — 20,000 Days & 5,000 Range Queries Benchmark
# Loop grand total  : 68164348932 in 0.444455 seconds
# Prefix grand total: 68164348932 in 0.001091 seconds
# Totals match      : True
#
# Task 4 — count_ranges_with_total
# Sample [2000, 3000, 5000, 2000, 3000], target=5000 -> 3 ranges
# Sample [2000, 3000, 5000, 2000, 3000], target=100  -> 0 ranges

