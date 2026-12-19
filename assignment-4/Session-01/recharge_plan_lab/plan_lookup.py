"""Recharge Plan Lookup Lab (Session 1: What is DSA & Why It Matters).

Compares three lookup approaches on sorted mobile recharge plan prices:
1. Full scan (linear search without using sorted order)
2. Early stop (linear search stopping once a larger price is seen)
3. Dictionary lookup (O(1) hash table lookup without any loop)
"""

import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# At least 12 fictional mobile recharge plan prices (₹19 to ₹999) in ascending order
PLAN_PRICES = [19, 29, 49, 79, 149, 199, 239, 299, 399, 599, 799, 999]

# Dictionary mapping each plan price to its validity in days (28, 56, or 84)
plan_validity = {
    19: 28,
    29: 28,
    49: 28,
    79: 28,
    149: 28,
    199: 28,
    239: 28,
    299: 28,
    399: 56,
    599: 56,
    799: 84,
    999: 84,
}


def full_scan_lookup(target_price: int) -> int:
    """Task 1: Find target_price using a for loop over PLAN_PRICES.

    Returns the number of plans checked.
    """
    steps = 0
    for idx, price in enumerate(PLAN_PRICES, start=1):
        steps += 1
        if price == target_price:
            print(f"Plan ₹{target_price} found at position {idx} (1-based). Plans checked: {steps}")
            return steps

    print(f"No plan at this price. Plans checked: {steps}")
    return steps


def early_stop_lookup(target_price: int) -> int:
    """Task 2: Use ascending order to stop as soon as a plan price exceeds target_price.

    Returns the number of plans checked.
    """
    steps = 0
    for idx, price in enumerate(PLAN_PRICES, start=1):
        steps += 1
        if price == target_price:
            print(f"Plan ₹{target_price} found at position {idx} (1-based). Plans checked: {steps}")
            return steps
        if price > target_price:
            print(
                f"No plan at this price (stopped early at ₹{price} > ₹{target_price}). "
                f"Plans checked: {steps}"
            )
            return steps

    print(f"No plan at this price. Plans checked: {steps}")
    return steps


def dictionary_lookup(target_price: int) -> int:
    """Task 3: Find plan validity with a single dictionary lookup (no loops).

    Returns the number of steps used (always 1).
    """
    steps = 1
    validity = plan_validity.get(target_price)
    if validity is not None:
        print(f"Plan ₹{target_price} found: validity is {validity} days. Steps used: {steps}")
    else:
        print(f"No plan at this price. Steps used: {steps}")
    return steps


def main() -> None:
    """Task 4: Interactive menu to test all three lookup methods."""
    methods = {
        "1": ("Full Scan", full_scan_lookup),
        "2": ("Early Stop", early_stop_lookup),
        "3": ("Dictionary Lookup", dictionary_lookup),
    }

    while True:
        print("\n--- Recharge Plan Lookup Menu ---")
        print("1. Method 1: Full Scan (for loop)")
        print("2. Method 2: Early Stop (sorted ascending order)")
        print("3. Method 3: Dictionary Lookup (no loop)")
        print("4. Exit")

        choice = input("Pick a method (1, 2, 3, or 4 to exit): ").strip()
        if choice == "4":
            print("Exiting Recharge Plan Lookup.")
            break
        if choice not in methods:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")
            continue

        raw_price = input("Enter recharge plan price (e.g., 19, 239, 100, 2000): ").strip()
        try:
            target_price = int(raw_price)
        except ValueError:
            print("Invalid price. Please enter an integer number.")
            continue

        method_name, lookup_fn = methods[choice]
        print(f"[{method_name}] Checking price ₹{target_price}...")
        steps = lookup_fn(target_price)
        print(f"Total steps used by {method_name}: {steps}")


if __name__ == "__main__":
    main()

# ==============================================================================
# Test Outputs (Tasks 1, 2, 3 & 4)
# ==============================================================================
#
# --- Task 1 Test (Method 1: Full Scan with 239 and 500) ---
# [Full Scan] Checking price ₹239...
# Plan ₹239 found at position 7 (1-based). Plans checked: 7
# Total steps used by Full Scan: 7
#
# [Full Scan] Checking price ₹500...
# No plan at this price. Plans checked: 12
# Total steps used by Full Scan: 12
#
# --- Task 4 Runs (Prices: 19, 239, 100, 2000 across all 3 methods) ---
#
# Method 1 (Full Scan):
# [Full Scan] Checking price ₹19...
# Plan ₹19 found at position 1 (1-based). Plans checked: 1
# Total steps used by Full Scan: 1
#
# [Full Scan] Checking price ₹239...
# Plan ₹239 found at position 7 (1-based). Plans checked: 7
# Total steps used by Full Scan: 7
#
# [Full Scan] Checking price ₹100...
# No plan at this price. Plans checked: 12
# Total steps used by Full Scan: 12
#
# [Full Scan] Checking price ₹2000...
# No plan at this price. Plans checked: 12
# Total steps used by Full Scan: 12
#
# Method 2 (Early Stop):
# [Early Stop] Checking price ₹19...
# Plan ₹19 found at position 1 (1-based). Plans checked: 1
# Total steps used by Early Stop: 1
#
# [Early Stop] Checking price ₹239...
# Plan ₹239 found at position 7 (1-based). Plans checked: 7
# Total steps used by Early Stop: 7
#
# [Early Stop] Checking price ₹100...
# No plan at this price (stopped early at ₹149 > ₹100). Plans checked: 5
# Total steps used by Early Stop: 5
#
# [Early Stop] Checking price ₹2000...
# No plan at this price. Plans checked: 12
# Total steps used by Early Stop: 12
#
# Method 3 (Dictionary Lookup):
# [Dictionary Lookup] Checking price ₹19...
# Plan ₹19 found: validity is 28 days. Steps used: 1
# Total steps used by Dictionary Lookup: 1
#
# [Dictionary Lookup] Checking price ₹239...
# Plan ₹239 found: validity is 28 days. Steps used: 1
# Total steps used by Dictionary Lookup: 1
#
# [Dictionary Lookup] Checking price ₹100...
# No plan at this price. Steps used: 1
# Total steps used by Dictionary Lookup: 1
#
# [Dictionary Lookup] Checking price ₹2000...
# No plan at this price. Steps used: 1
# Total steps used by Dictionary Lookup: 1

