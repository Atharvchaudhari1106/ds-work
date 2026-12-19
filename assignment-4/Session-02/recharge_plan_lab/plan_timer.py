"""Recharge Plan Timer Lab (Session 2: Time & Space Complexity - Basics).

Measures and compares runtime scaling across O(1), O(n), and O(n^2) operations
on lists of random mobile recharge plan prices.
"""

import random
import sys
import time

# Ensure superscript '²' prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def total_price(prices: list[int]) -> int:
    """Task 1: Add up all prices using one for loop (without built-in sum)."""
    total = 0
    for price in prices:
        total += price
    return total


def count_pairs(prices: list[int], target: int) -> int:
    """Task 2: Count pairs of different plans whose prices add up to target."""
    count = 0
    n = len(prices)
    for i in range(n):
        price_i = prices[i]
        for j in range(i + 1, n):
            if price_i + prices[j] == target:
                count += 1
    return count


def first_above(prices: list[int], limit: int) -> int:
    """Task 3: Return the index of the first price strictly above limit, or -1."""
    for idx, price in enumerate(prices):
        if price > limit:
            return idx
    return -1


def plan_at(prices: list[int], index: int) -> int:
    """Task 4: Return one price by index position in O(1) time."""
    return prices[index]


def build_random_prices(n: int) -> list[int]:
    """Generate a list of n random recharge plan prices between 19 and 999."""
    return [random.randint(19, 999) for _ in range(n)]


def main() -> None:
    """Run all Session 2 benchmarks and print comparison tables."""
    random.seed(42)

    sizes = [1000, 2000, 4000]
    price_lists = {n: build_random_prices(n) for n in sizes}

    # --- Task 1: total_price timing table ---
    print("Task 1: total_price(prices) — O(n)")
    print(f"{'n':>8} | {'Seconds Taken':>14}")
    print("-" * 25)
    for n in sizes:
        prices = price_lists[n]
        start = time.perf_counter()
        _ = total_price(prices)
        elapsed = time.perf_counter() - start
        print(f"{n:>8} | {elapsed:>14.6f}")

    # --- Task 2: count_pairs timing table with growth factor ---
    print("\nTask 2: count_pairs(prices, 1000) — O(n²)")
    print(f"{'n':>8} | {'Seconds Taken':>14} | {'Ratio vs Prev':>14}")
    print("-" * 42)
    prev_time = None
    for n in sizes:
        prices = price_lists[n]
        start = time.perf_counter()
        _ = count_pairs(prices, 1000)
        elapsed = time.perf_counter() - start
        if prev_time is None or prev_time == 0:
            ratio_str = "—"
        else:
            ratio_str = f"{elapsed / prev_time:.2f}x"
        print(f"{n:>8} | {elapsed:>14.6f} | {ratio_str:>14}")
        prev_time = elapsed

    # --- Task 3: first_above best case vs worst case on 200,000 prices ---
    large_prices = build_random_prices(200000)

    start_best = time.perf_counter()
    best_pos = first_above(large_prices, 0)
    best_time = time.perf_counter() - start_best

    start_worst = time.perf_counter()
    worst_pos = first_above(large_prices, 5000)
    worst_time = time.perf_counter() - start_worst

    print("\nTask 3: first_above(prices, limit) on n = 200000")
    print(f"Best case  (limit=0,    pos={best_pos:>2}): {best_time:.6f} seconds")
    print(f"Worst case (limit=5000, pos={worst_pos:>2}): {worst_time:.6f} seconds")

    # --- Task 4: Final comparison table on n = 2000 ---
    prices_2000 = price_lists[2000]

    start_o1 = time.perf_counter()
    _ = plan_at(prices_2000, 1000)
    time_o1 = time.perf_counter() - start_o1

    start_on = time.perf_counter()
    _ = total_price(prices_2000)
    time_on = time.perf_counter() - start_on

    start_on2 = time.perf_counter()
    _ = count_pairs(prices_2000, 1000)
    time_on2 = time.perf_counter() - start_on2

    print("\nTask 4: Complexity Comparison on n = 2000")
    print(f"{'Function':<15} | {'Complexity':<10} | {'Seconds Taken':>14}")
    print("-" * 45)
    print(f"{'plan_at':<15} | {'O(1)':<10} | {time_o1:>14.6f}")
    print(f"{'total_price':<15} | {'O(n)':<10} | {time_on:>14.6f}")
    print(f"{'count_pairs':<15} | {'O(n²)':<10} | {time_on2:>14.6f}")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Output (python recharge_plan_lab/plan_timer.py)
# ==============================================================================
# Task 1: total_price(prices) — O(n)
#        n |  Seconds Taken
# -------------------------
#     1000 |       0.000018
#     2000 |       0.000035
#     4000 |       0.000065
#
# Task 2: count_pairs(prices, 1000) — O(n²)
#        n |  Seconds Taken |  Ratio vs Prev
# ------------------------------------------
#     1000 |       0.013151 |              —
#     2000 |       0.053953 |          4.10x
#     4000 |       0.202540 |          3.75x
#
# Task 3: first_above(prices, limit) on n = 200000
# Best case  (limit=0,    pos= 0): 0.000005 seconds
# Worst case (limit=5000, pos=-1): 0.004943 seconds
#
# Task 4: Complexity Comparison on n = 2000
# Function        | Complexity |  Seconds Taken
# ---------------------------------------------
# plan_at         | O(1)       |       0.000001
# total_price     | O(n)       |       0.000031
# count_pairs     | O(n²)      |       0.050215

