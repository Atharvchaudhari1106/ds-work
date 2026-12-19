"""Complexity Lab (Session 30: Review + Industry Interview Preparation).

Implements:
1. measure(func, sizes) — best-of-3 timing over list(range(n))
2. growth_label(timings) — classifies empirical scaling ratio into Big-O labels
"""

import time
from collections.abc import Callable


def measure(func: Callable[[list[int]], object], sizes: list[int]) -> list[tuple[int, float]]:
    """Task 1: Time func(list(range(n))) taking the best of 3 runs for each n."""
    results: list[tuple[int, float]] = []
    for n in sizes:
        data = list(range(n))
        best_time = float("inf")
        for _ in range(3):
            start = time.perf_counter()
            func(data)
            elapsed = time.perf_counter() - start
            if elapsed < best_time:
                best_time = elapsed
        results.append((n, best_time))
    return results


def growth_label(timings: list[tuple[int, float]]) -> str:
    """Task 2: Classify growth from average doubling ratio (<1.4, 1.4..2.8, >2.8)."""
    if len(timings) < 2:
        return "Insufficient data"

    ratios: list[float] = []
    for i in range(1, len(timings)):
        prev_time = timings[i - 1][1]
        curr_time = timings[i][1]
        if prev_time > 0:
            ratios.append(curr_time / prev_time)

    if not ratios:
        return "O(1) or O(log n)"

    avg_ratio = sum(ratios) / len(ratios)
    if avg_ratio < 1.4:
        return "O(1) or O(log n)"
    if avg_ratio <= 2.8:
        return "O(n)"
    return "O(n squared)"


def first_item(data: list[int]) -> int | None:
    """O(1) constant-time sample function."""
    return data[0] if data else None


def total(data: list[int]) -> int:
    """Task 1: O(n) loop summation."""
    running = 0
    for val in data:
        running += val
    return running


def count_equal_pairs(data: list[int]) -> int:
    """Task 2: O(n^2) nested-loop comparison function."""
    count = 0
    n = len(data)
    for i in range(n):
        for j in range(i + 1, n):
            if data[i] == data[j]:
                count += 1
    return count


if __name__ == "__main__":
    print("=== Task 1: measure(total, [1000, 2000, 4000, 8000]) ===")
    total_timings = measure(total, [1000, 2000, 4000, 8000])
    print(f"{'n':>8} | {'Best Seconds':>14}")
    print("-" * 25)
    for n, secs in total_timings:
        print(f"{n:>8} | {secs:>14.6f}")

    print("\n=== Task 2: growth_label on [500, 1000, 2000, 4000] ===")
    sizes_t2 = [500, 1000, 2000, 4000]
    for fn in (first_item, total, count_equal_pairs):
        fn_timings = measure(fn, sizes_t2)
        print(f"{fn.__name__:<20} -> {growth_label(fn_timings)}")
