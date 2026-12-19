"""Society Dues Recursion (Session 18: Recursion Problem Practice).

Implements:
1. digit_sum(n) & check_digit(n) — recursive digital root (no loops or str())
2. late_fee(months_late) — recursive doubling fee (no loops, **, or pow())
3. total_dues(wing_data) — recursive nested-list sum at arbitrary depth
4. Menu with negative-input validation ('Invalid input')
"""

import ast
import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def digit_sum(n: int) -> int:
    """Task 1: Recursively sum the digits of non-negative integer n (no loops or str)."""
    if n < 10:
        return n
    return (n % 10) + digit_sum(n // 10)


def check_digit(n: int) -> int:
    """Task 1: Repeat digit_sum recursively until a single digit remains."""
    if n < 10:
        return n
    return check_digit(digit_sum(n))


def late_fee(months_late: int) -> int:
    """Task 2: Return ₹0 for 0 months, ₹50 for 1, doubling each extra month."""
    if months_late == 0:
        return 0
    if months_late == 1:
        return 50
    return 2 * late_fee(months_late - 1)


def total_dues(wing_data: list) -> int:
    """Task 3: Recursively sum all numbers inside a nested list at any depth."""
    total = 0
    for item in wing_data:
        if type(item) == list:
            total += total_dues(item)
        else:
            total += item
    return total


def run_builtin_tests() -> None:
    """Run all required Session 18 test cases (Tasks 1-3)."""
    print("=== Task 1: Flat Check-Digit Table ===")
    print(f"{'Flat No.':>8} | {'Check Digit':>11}")
    print("-" * 22)
    for flat in (101, 305, 410, 999, 1204):
        print(f"{flat:>8} | {check_digit(flat):>11}")

    print("\n=== Task 2: Late Fee Schedule ===")
    for months in (0, 1, 4, 8):
        print(f"{months} month(s) late -> ₹{late_fee(months)}")

    print("\n=== Task 3: Nested Wing Dues ===")
    sample_wing = [1200, [800, 1500], [[400], 600]]
    print(f"total_dues({sample_wing}) -> ₹{total_dues(sample_wing)}")
    print(f"total_dues([]) -> ₹{total_dues([])}")


def main() -> None:
    """Task 4: Interactive menu validating negative flat numbers and months."""
    while True:
        print("\n--- Society Dues Recursion Menu (Session 18) ---")
        print("1. Compute flat check digit")
        print("2. Compute late fee")
        print("3. Compute total dues from nested list")
        print("4. Run all Tasks 1-3 test cases")
        print("0. Exit")

        choice = input("Choose an option (0-4): ").strip()

        if choice == "0":
            print("Exiting Society Dues Calculator.")
            break

        elif choice == "1":
            flat = int(input("Enter flat number: ").strip())
            if flat < 0:
                print("Invalid input")
                continue
            print(f"Flat {flat} -> Check digit: {check_digit(flat)}")

        elif choice == "2":
            months = int(input("Enter months late: ").strip())
            if months < 0:
                print("Invalid input")
                continue
            print(f"{months} month(s) late -> Late fee: ₹{late_fee(months)}")

        elif choice == "3":
            raw = input("Enter nested dues list (e.g., [1200, [800, 1500], [[400], 600]]): ").strip()
            try:
                parsed = ast.literal_eval(raw)
            except (ValueError, SyntaxError):
                print("Invalid input")
                continue
            if type(parsed) != list:
                print("Invalid input")
                continue
            print(f"Total wing dues: ₹{total_dues(parsed)}")

        elif choice == "4":
            run_builtin_tests()

        else:
            print("Invalid option. Please choose 0-4.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# === Task 1: Flat Check-Digit Table ===
# Flat No. | Check Digit
# ----------------------
#      101 |           2
#      305 |           8
#      410 |           5
#      999 |           9
#     1204 |           7
#
# === Task 2: Late Fee Schedule ===
# 0 month(s) late -> ₹0
# 1 month(s) late -> ₹50
# 4 month(s) late -> ₹400
# 8 month(s) late -> ₹6400
#
# === Task 3: Nested Wing Dues ===
# total_dues([1200, [800, 1500], [[400], 600]]) -> ₹4500
# total_dues([]) -> ₹0
#
# === Task 4: Negative Input Validation ===
# Flat -5   -> Invalid input
# Months -2 -> Invalid input

