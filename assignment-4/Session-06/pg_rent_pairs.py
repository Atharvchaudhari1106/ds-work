"""PG Rent Pairs (Session 6: Two Pointer Technique).

Demonstrates three two-pointer patterns on sorted lists of monthly PG room rents:
1. Opposite-ends two pointers: find_rent_pair(rents, budget)
2. Slow/fast pointers in place: remove_duplicate_rents(rents)
3. Two-list merge pointers: merge_rents(list_a, list_b)
"""

import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Default sorted list of 10 monthly PG room rents (₹4500 to ₹15000)
DEFAULT_RENTS = [4500, 5200, 6000, 7200, 8000, 9500, 10500, 12000, 13500, 15000]


def find_rent_pair(rents: list[int], budget: int) -> tuple[int, int] | None:
    """Task 1: Find two positions whose rents sum to budget using two pointers."""
    left = 0
    right = len(rents) - 1

    while left < right:
        current_sum = rents[left] + rents[right]
        if current_sum == budget:
            return left, right
        if current_sum < budget:
            left += 1
        else:
            right -= 1

    return None


def remove_duplicate_rents(rents: list[int]) -> int:
    """Task 2: Deduplicate a sorted list in place using slow and fast pointers."""
    if not rents:
        return 0

    slow = 0
    for fast in range(1, len(rents)):
        if rents[fast] != rents[slow]:
            slow += 1
            rents[slow] = rents[fast]

    return slow + 1


def merge_rents(list_a: list[int], list_b: list[int]) -> list[int]:
    """Task 3: Merge two sorted rent lists into a new sorted list using two pointers."""
    merged: list[int] = []
    i = 0
    j = 0

    while i < len(list_a) and j < len(list_b):
        if list_a[i] <= list_b[j]:
            merged.append(list_a[i])
            i += 1
        else:
            merged.append(list_b[j])
            j += 1

    while i < len(list_a):
        merged.append(list_a[i])
        i += 1

    while j < len(list_b):
        merged.append(list_b[j])
        j += 1

    return merged


def parse_rent_list(raw: str) -> list[int]:
    """Convert comma-separated rent text into a list of integers."""
    cleaned = raw.strip()
    if not cleaned:
        return []
    return [int(piece.strip()) for piece in cleaned.split(",") if piece.strip()]


def main() -> None:
    """Task 4: Interactive menu for running all three two-pointer functions."""
    print("Default PG rents (10 rooms):", DEFAULT_RENTS)

    while True:
        print("\n--- PG Rent Pairs Menu (Session 6) ---")
        print("1. Find rent pair for budget (two pointers)")
        print("2. Remove duplicate rents in place (slow/fast pointers)")
        print("3. Merge two sorted rent lists (two-list pointers)")
        print("0. Exit")

        choice = input("Choose an option (0-3): ").strip()

        if choice == "0":
            print("Exiting PG Rent Pairs.")
            break

        elif choice == "1":
            raw_rents = input("Enter sorted rents (comma-separated, or blank for default): ")
            rents = parse_rent_list(raw_rents) if raw_rents.strip() else list(DEFAULT_RENTS)
            budget = int(input("Enter target budget (₹): ").strip())
            result = find_rent_pair(rents, budget)
            if result is not None:
                i, j = result
                print(f"Pair found at positions ({i}, {j}): ₹{rents[i]} + ₹{rents[j]} = ₹{budget}")
            else:
                print(f"No rent pair sums to ₹{budget}: {result}")

        elif choice == "2":
            raw_rents = input("Enter sorted rents with duplicates (comma-separated): ")
            rents = parse_rent_list(raw_rents)
            count = remove_duplicate_rents(rents)
            print(f"Unique rent count: {count}")
            print(f"Unique rents (rents[:{count}]): {rents[:count]}")

        elif choice == "3":
            list_a = parse_rent_list(input("Enter first sorted rent list (comma-separated): "))
            list_b = parse_rent_list(input("Enter second sorted rent list (comma-separated): "))
            merged = merge_rents(list_a, list_b)
            print("Merged sorted rents:", merged)

        else:
            print("Invalid option. Please choose 0-3.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# Task 1 — find_rent_pair (10 sorted rents: 4500..15000):
# Pair found at positions (3, 4): ₹7200 + ₹8000 = ₹15200
# No rent pair sums to ₹10000: None
# Pair found at positions (0, 9): ₹4500 + ₹15000 = ₹19500
#
# Task 2 — remove_duplicate_rents (12 rents, ₹6000 x3 and ₹9500 x2):
# Unique rent count: 9
# Unique rents (rents[:9]): [4500, 5200, 6000, 7200, 8000, 9500, 11000, 13000, 15000]
#
# Task 3 — merge_rents (6 + 4 rents, and 6 + empty list):
# Merged sorted rents: [4500, 5000, 6000, 6000, 7500, 8500, 9500, 12000, 14000, 15000]
# Merged sorted rents: [4500, 6000, 7500, 9500, 12000, 14000]

