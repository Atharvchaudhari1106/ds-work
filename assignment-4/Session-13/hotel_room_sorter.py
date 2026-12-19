"""Hotel Room Sorter (Session 13: Basic Sorting - Bubble & Selection).

Implements:
1. bubble_sort_by_tariff(rooms) — standard bubble sort on a copy
2. bubble_sort_early_exit(rooms) — early-exit bubble sort tracking passes
3. selection_sort_by_tariff(rooms, highest_first=False) — selection sort both ways
4. Benchmark comparing early-exit bubble sort vs. selection sort on n=1000 and n=2000
"""

import random
import sys
import time

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 8 fictional hotel rooms as (room_number, nightly_tariff_in_₹)
ROOMS: list[tuple[int, int]] = [
    (101, 2400),
    (102, 1800),
    (103, 3200),
    (104, 1500),
    (105, 2800),
    (106, 1800),
    (107, 4000),
    (108, 2100),
]


def bubble_sort_by_tariff(rooms: list[tuple[int, int]]) -> tuple[list[tuple[int, int]], int, int]:
    """Task 1: Sort a copy by tariff (lowest first); return (sorted_list, comparisons, swaps)."""
    arr = list(rooms)
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        for j in range(n - 1 - i):
            comparisons += 1
            if arr[j][1] > arr[j + 1][1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1

    return arr, comparisons, swaps


def bubble_sort_early_exit(
    rooms: list[tuple[int, int]],
) -> tuple[list[tuple[int, int]], int, int, int]:
    """Task 2: Early-exit bubble sort; return (sorted_list, comparisons, swaps, passes)."""
    arr = list(rooms)
    n = len(arr)
    comparisons = 0
    swaps = 0
    passes = 0

    for i in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            comparisons += 1
            if arr[j][1] > arr[j + 1][1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
        if not swapped:
            break

    return arr, comparisons, swaps, passes


def _selection_sort_with_stats(
    rooms: list[tuple[int, int]], highest_first: bool = False
) -> tuple[list[tuple[int, int]], int, int]:
    """Internal selection sort helper returning (sorted_list, comparisons, swaps)."""
    arr = list(rooms)
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n - 1):
        best_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            if highest_first:
                if arr[j][1] > arr[best_idx][1]:
                    best_idx = j
            else:
                if arr[j][1] < arr[best_idx][1]:
                    best_idx = j
        if best_idx != i:
            arr[i], arr[best_idx] = arr[best_idx], arr[i]
            swaps += 1

    return arr, comparisons, swaps


def selection_sort_by_tariff(
    rooms: list[tuple[int, int]], highest_first: bool = False
) -> tuple[list[tuple[int, int]], int]:
    """Task 3: Selection sort on a copy; return (sorted_list, swaps)."""
    sorted_rooms, _, swaps = _selection_sort_with_stats(rooms, highest_first=highest_first)
    return sorted_rooms, swaps


def run_benchmark() -> None:
    """Task 4: Benchmark early-exit bubble sort and selection sort on 1000 & 2000 rooms."""
    random.seed(42)
    sizes = [1000, 2000]

    print("\nSorting Benchmark (Random Tariffs ₹800..₹9000)")
    print(f"{'n':>6} | {'Algorithm':<22} | {'Comparisons':>12} | {'Swaps':>10} | {'Seconds':>10}")
    print("-" * 70)

    for n in sizes:
        sample = [(1000 + i, random.randint(800, 9000)) for i in range(n)]

        t0 = time.perf_counter()
        _, b_comps, b_swaps, _ = bubble_sort_early_exit(sample)
        b_time = time.perf_counter() - t0

        t1 = time.perf_counter()
        _, s_comps, s_swaps = _selection_sort_with_stats(sample, highest_first=False)
        s_time = time.perf_counter() - t1

        print(f"{n:>6} | {'Bubble (Early Exit)':<22} | {b_comps:>12} | {b_swaps:>10} | {b_time:>10.6f}")
        print(f"{n:>6} | {'Selection Sort':<22} | {s_comps:>12} | {s_swaps:>10} | {s_time:>10.6f}")


def main() -> None:
    """Task 4: Interactive menu for all three sorts and the scaling benchmark."""
    print("8-Room Hotel Tariffs:", ROOMS)

    while True:
        print("\n--- Hotel Room Sorter Menu (Session 13) ---")
        print("1. Bubble sort by tariff (standard)")
        print("2. Bubble sort with early exit (passes on 8-room, sorted & reversed)")
        print("3. Selection sort by tariff (lowest-first & highest-first)")
        print("4. Run random benchmark (n = 1000 and n = 2000)")
        print("0. Exit")

        choice = input("Choose an option (0-4): ").strip()

        if choice == "0":
            print("Exiting Hotel Room Sorter.")
            break

        elif choice == "1":
            sorted_rooms, comps, swaps = bubble_sort_by_tariff(ROOMS)
            print("Bubble sorted (lowest first):", sorted_rooms)
            print(f"Comparisons: {comps}, Swaps: {swaps}")

        elif choice == "2":
            sorted_asc, comps1, swaps1, passes1 = bubble_sort_early_exit(ROOMS)
            _, comps2, swaps2, passes2 = bubble_sort_early_exit(sorted_asc)
            desc_rooms, _ = selection_sort_by_tariff(ROOMS, highest_first=True)
            _, comps3, swaps3, passes3 = bubble_sort_early_exit(desc_rooms)

            print(f"Original 8-room list -> passes: {passes1}, comparisons: {comps1}, swaps: {swaps1}")
            print(f"Already sorted list  -> passes: {passes2}, comparisons: {comps2}, swaps: {swaps2}")
            print(f"Highest-to-lowest    -> passes: {passes3}, comparisons: {comps3}, swaps: {swaps3}")

        elif choice == "3":
            asc_rooms, asc_swaps = selection_sort_by_tariff(ROOMS, highest_first=False)
            desc_rooms, desc_swaps = selection_sort_by_tariff(ROOMS, highest_first=True)
            print(f"Selection lowest-first  (swaps={asc_swaps}): {asc_rooms}")
            print(f"Selection highest-first (swaps={desc_swaps}): {desc_rooms}")

        elif choice == "4":
            run_benchmark()

        else:
            print("Invalid option. Please choose 0-4.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs & Benchmark Table (Tasks 1-4)
# ==============================================================================
# Task 1 — bubble_sort_by_tariff(ROOMS):
# Bubble sorted (lowest first): [(104, 1500), (102, 1800), (106, 1800), (108, 2100), (101, 2400), (105, 2800), (103, 3200), (107, 4000)]
# Comparisons: 28, Swaps: 12
#
# Task 2 — bubble_sort_early_exit passes:
# Original 8-room list -> passes: 5, comparisons: 25, swaps: 12
# Already sorted list  -> passes: 1, comparisons: 7, swaps: 0
# Highest-to-lowest    -> passes: 7, comparisons: 28, swaps: 27
#
# Task 3 — selection_sort_by_tariff:
# Selection lowest-first  (swaps=6): [(104, 1500), (102, 1800), (106, 1800), (108, 2100), (101, 2400), (105, 2800), (103, 3200), (107, 4000)]
# Selection highest-first (swaps=6): [(107, 4000), (103, 3200), (105, 2800), (101, 2400), (108, 2100), (106, 1800), (102, 1800), (104, 1500)]
#
# Task 4 — Sorting Benchmark (Random Tariffs ₹800..₹9000):
#      n | Algorithm              |  Comparisons |      Swaps |    Seconds
# ----------------------------------------------------------------------
#   1000 | Bubble (Early Exit)    |       497085 |     235494 |   0.037287
#   1000 | Selection Sort         |       499500 |        994 |   0.021326
#   2000 | Bubble (Early Exit)    |      1998724 |    1014078 |   0.147367
#   2000 | Selection Sort         |      1999000 |       1991 |   0.087860

