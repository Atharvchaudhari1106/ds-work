"""Membership & Internal Data Structure Benchmark (Session 3).

Compares internal Python data structure performance:
1. List membership (`in`) vs. Set membership (`in`) across 1,000 lookups on 50,000 items
2. Dictionary lookup (`dict.get()`) vs. List of (code, price) tuples linear scan
3. List `append()` vs. `insert(0, item)` across 20,000 insertions
"""

import time

SAMPLE_PRICES = [19, 29, 49, 79, 149, 199, 239, 299, 399, 599, 799, 999]


def main() -> None:
    """Run all Session 3 benchmarks and print the summary table."""
    # --- Task 1: Build 50,000 subscriber codes and 1,000 lookup codes (500 in, 500 out) ---
    subscriber_list = [f"SUB{i:05d}" for i in range(1, 50001)]
    present_codes = [f"SUB{i * 100:05d}" for i in range(1, 501)]  # SUB00100 .. SUB50000
    missing_codes = [f"SUB{i:05d}" for i in range(90001, 90501)]  # SUB90001 .. SUB90500
    lookup_codes = present_codes + missing_codes

    start = time.perf_counter()
    list_hits = 0
    for code in lookup_codes:
        if code in subscriber_list:
            list_hits += 1
    list_membership_time = time.perf_counter() - start

    print(f"Task 1 - List membership (1,000 checks, {list_hits} hits): {list_membership_time:.6f} seconds")

    # --- Task 2: Build set once outside timed section and compare ---
    subscriber_set = set(subscriber_list)

    start = time.perf_counter()
    set_hits = 0
    for code in lookup_codes:
        if code in subscriber_set:
            set_hits += 1
    set_membership_time = time.perf_counter() - start

    speedup = list_membership_time / set_membership_time if set_membership_time > 0 else float("inf")
    print(f"\nTask 2 - List vs Set membership ({set_hits} hits):")
    print(f"  List time: {list_membership_time:.6f} seconds")
    print(f"  Set time : {set_membership_time:.6f} seconds")
    print(f"  Set was {speedup:.1f}x faster than list")

    # --- Task 3: Dictionary lookup (dict.get) vs list of (code, price) tuples ---
    subscriber_plans = {
        code: SAMPLE_PRICES[idx % len(SAMPLE_PRICES)]
        for idx, code in enumerate(subscriber_list)
    }
    plan_tuples = list(subscriber_plans.items())

    start = time.perf_counter()
    dict_found = 0
    for code in lookup_codes:
        price = subscriber_plans.get(code)
        if price is not None:
            dict_found += 1
    dict_lookup_time = time.perf_counter() - start

    start = time.perf_counter()
    tuple_found = 0
    for code in lookup_codes:
        price = None
        for item_code, item_price in plan_tuples:
            if item_code == code:
                price = item_price
                break
        if price is not None:
            tuple_found += 1
    tuple_lookup_time = time.perf_counter() - start

    print(f"\nTask 3 - Dictionary vs Tuple-List lookup ({dict_found}/{tuple_found} found):")
    print(f"  Dictionary (dict.get) time: {dict_lookup_time:.6f} seconds")
    print(f"  Tuple-list (for loop) time: {tuple_lookup_time:.6f} seconds")

    # --- Task 4: 20,000 append() vs 20,000 insert(0, item) ---
    append_list = []
    start = time.perf_counter()
    for i in range(20000):
        append_list.append(i)
    append_time = time.perf_counter() - start

    insert_list = []
    start = time.perf_counter()
    for i in range(20000):
        insert_list.insert(0, i)
    insert_front_time = time.perf_counter() - start

    print(f"\nTask 4 - List growth (20,000 items):")
    print(f"  append() time       : {append_time:.6f} seconds")
    print(f"  insert(0, item) time: {insert_front_time:.6f} seconds")

    # --- Summary Table ---
    print("\nSummary Table: Internal Python Data Structures")
    print(f"{'Operation':<34} | {'Workload':<16} | {'Seconds':>10}")
    print("-" * 66)
    print(f"{'List membership (in)':<34} | {'1,000 lookups':<16} | {list_membership_time:>10.6f}")
    print(f"{'Set membership (in)':<34} | {'1,000 lookups':<16} | {set_membership_time:>10.6f}")
    print(f"{'Dictionary lookup (dict.get)':<34} | {'1,000 lookups':<16} | {dict_lookup_time:>10.6f}")
    print(f"{'Tuple-list lookup (for loop)':<34} | {'1,000 lookups':<16} | {tuple_lookup_time:>10.6f}")
    print(f"{'List append()':<34} | {'20,000 inserts':<16} | {append_time:>10.6f}")
    print(f"{'List insert(0, item) at front':<34} | {'20,000 inserts':<16} | {insert_front_time:>10.6f}")


if __name__ == "__main__":
    main()

# ==============================================================================
# Summary Table Output (python recharge_plan_lab/membership_test.py)
# ==============================================================================
# Summary Table: Internal Python Data Structures
# Operation                          | Workload         |    Seconds
# ------------------------------------------------------------------
# List membership (in)               | 1,000 lookups    |   0.227715
# Set membership (in)                | 1,000 lookups    |   0.000046
# Dictionary lookup (dict.get)       | 1,000 lookups    |   0.000059
# Tuple-list lookup (for loop)       | 1,000 lookups    |   0.651954
# List append()                      | 20,000 inserts   |   0.000420
# List insert(0, item) at front      | 20,000 inserts   |   0.031203

