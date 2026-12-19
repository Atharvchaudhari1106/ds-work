"""Hardware Stock Search (Session 12: Linear & Binary Search).

Implements:
1. linear_search_name(stock, name) — case-insensitive name search
2. binary_search_code(stock, code) — iterative low/high/mid code search (no bisect/recursion)
3. is_sorted_by_code(stock) & linear_search_code(stock, code) — sorted-check fallback
4. Menu with a 5-code comparison table between linear and binary search
"""

import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# 15 hardware shop products as (code, name, price in ₹) in ascending 3-digit code order
STOCK: list[tuple[int, str, int]] = [
    (101, "Claw Hammer", 250),
    (108, "Screwdriver Set", 320),
    (115, "Adjustable Wrench", 410),
    (122, "Measuring Tape", 150),
    (129, "Wire Cutter", 220),
    (136, "Spirit Level", 380),
    (143, "Hacksaw Frame", 290),
    (150, "Allen Key Set", 180),
    (157, "Drill Bit Pack", 540),
    (164, "Paint Roller", 190),
    (171, "Sandpaper Sheet", 45),
    (178, "Padlock Heavy", 460),
    (185, "PVC Pipe Cutter", 350),
    (192, "Pliers Combination", 275),
    (199, "Electric Tester", 95),
]


def linear_search_name(stock: list[tuple[int, str, int]], name: str) -> tuple[int, int]:
    """Task 1: Case-insensitive linear search by name; returns (index, comparisons)."""
    target = name.strip().lower()
    comparisons = 0
    for idx, product in enumerate(stock):
        comparisons += 1
        if product[1].lower() == target:
            return idx, comparisons
    return -1, comparisons


def binary_search_code(stock: list[tuple[int, str, int]], code: int) -> tuple[int, int]:
    """Task 2: Iterative binary search by 3-digit code; returns (index, comparisons)."""
    low = 0
    high = len(stock) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        mid_code = stock[mid][0]
        comparisons += 1
        if mid_code == code:
            return mid, comparisons
        if mid_code < code:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons


def is_sorted_by_code(stock: list[tuple[int, str, int]]) -> bool:
    """Task 3: Check with a loop whether stock is sorted in ascending code order."""
    for i in range(len(stock) - 1):
        if stock[i][0] > stock[i + 1][0]:
            return False
    return True


def linear_search_code(stock: list[tuple[int, str, int]], code: int) -> tuple[int, int]:
    """Task 3: Linear search by product code; returns (index, comparisons)."""
    comparisons = 0
    for idx, product in enumerate(stock):
        comparisons += 1
        if product[0] == code:
            return idx, comparisons
    return -1, comparisons


def search_by_code(stock: list[tuple[int, str, int]], code: int) -> tuple[int, int]:
    """Task 3: Use binary search only if sorted; otherwise warn and use linear search."""
    if is_sorted_by_code(stock):
        return binary_search_code(stock, code)
    print("Warning: Stock is not sorted by code; falling back to linear search.")
    return linear_search_code(stock, code)


def print_comparison_table(codes: list[int]) -> None:
    """Task 4: Print comparisons used by linear vs. binary search for chosen codes."""
    print("\nLinear vs. Binary Search Comparison (15 Hardware Products)")
    print(f"{'Code':>6} | {'Status':<20} | {'Linear Comps':>12} | {'Binary Comps':>12}")
    print("-" * 59)
    for code in codes:
        lin_pos, lin_comps = linear_search_code(STOCK, code)
        bin_pos, bin_comps = binary_search_code(STOCK, code)
        status = STOCK[bin_pos][1] if bin_pos != -1 else "Not in stock"
        if lin_pos != bin_pos:
            status = "Mismatch"
        print(f"{code:>6} | {status:<20} | {lin_comps:>12} | {bin_comps:>12}")


def main() -> None:
    """Task 4: Interactive menu for searching hardware stock by name or code."""
    while True:
        print("\n--- Hardware Stock Search Menu (Session 12) ---")
        print("1. Search by product name (linear search)")
        print("2. Search by product code (binary if sorted, else linear fallback)")
        print("3. Show linear vs. binary comparison table for 5 codes")
        print("4. Test sorted check on swapped-copy stock")
        print("0. Exit")

        choice = input("Choose an option (0-4): ").strip()

        if choice == "0":
            print("Exiting Hardware Stock Search.")
            break

        elif choice == "1":
            name = input("Enter product name: ").strip()
            pos, comps = linear_search_name(STOCK, name)
            if pos != -1:
                code, prod_name, price = STOCK[pos]
                print(f"Found at position {pos} (code {code}, {prod_name}, ₹{price}) in {comps} comparison(s)")
            else:
                print(f"'{name}' not in stock (checked {comps} comparison(s))")

        elif choice == "2":
            code = int(input("Enter 3-digit product code: ").strip())
            pos, comps = search_by_code(STOCK, code)
            if pos != -1:
                prod_code, prod_name, price = STOCK[pos]
                print(f"Found at position {pos} (code {prod_code}, {prod_name}, ₹{price}) in {comps} comparison(s)")
            else:
                print(f"Code {code} not in stock (checked {comps} comparison(s))")

        elif choice == "3":
            sample_codes = [101, 150, 178, 199, 999]
            print_comparison_table(sample_codes)

        elif choice == "4":
            swapped_stock = list(STOCK)
            swapped_stock[2], swapped_stock[10] = swapped_stock[10], swapped_stock[2]
            print(f"Original sorted? {is_sorted_by_code(STOCK)} | Swapped copy sorted? {is_sorted_by_code(swapped_stock)}")
            pos, comps = search_by_code(swapped_stock, 171)
            print(f"Swapped-copy lookup for 171 -> position {pos}, {comps} comparison(s)")

        else:
            print("Invalid option. Please choose 0-4.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs & 5-Code Comparison Table (Tasks 1-4)
# ==============================================================================
# Task 1 — linear_search_name:
# Found at position 0 (code 101, Claw Hammer, ₹250) in 1 comparison(s)
# Found at position 14 (code 199, Electric Tester, ₹95) in 15 comparison(s)
# 'Chainsaw' not in stock (checked 15 comparison(s))
#
# Task 2 — binary_search_code:
# Code 101 -> position 0 in 4 comparison(s)
# Code 199 -> position 14 in 4 comparison(s)
# Code 150 -> position 7 in 1 comparison(s)
# Code 999 -> not in stock (checked 4 comparison(s))
#
# Task 3 — is_sorted_by_code & fallback:
# Original sorted? True | Swapped copy sorted? False
# Warning: Stock is not sorted by code; falling back to linear search.
# Swapped-copy lookup for 171 -> position 2, 3 comparison(s)
#
# Task 4 — 5-Code Linear vs. Binary Search Comparison Table:
# Linear vs. Binary Search Comparison (15 Hardware Products)
#   Code | Status               | Linear Comps | Binary Comps
# -----------------------------------------------------------
#    101 | Claw Hammer          |            1 |            4
#    150 | Allen Key Set        |            8 |            1
#    178 | Padlock Heavy        |           12 |            2
#    199 | Electric Tester      |           15 |            4
#    999 | Not in stock         |           15 |            4

