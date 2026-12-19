"""Co-op Bank Counter (Session 26: Greedy Approach - Intro Level).

Implements greedy algorithms for cash dispensing and customer scheduling:
1. dispense_notes(amount) — fewest Indian currency notes from ₹500..₹10
2. dispense_from_stock(amount) — stock-aware greedy dispensing (atomic update)
3. average_wait(service_minutes) & shortest_first_order(service_minutes)
4. Interactive menu with input validation for letters and negative numbers
"""

import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

DENOMINATIONS = [500, 200, 100, 50, 20, 10]
DEFAULT_STOCK = {500: 4, 200: 6, 100: 10, 50: 10, 20: 5, 10: 5}
stock: dict[int, int] = dict(DEFAULT_STOCK)


def dispense_notes(amount: int) -> dict[int, int] | None:
    """Task 1: Greedily dispense fewest notes from ₹500..₹10 for a multiple of 10."""
    if amount <= 0 or amount % 10 != 0:
        print("Amount must be a multiple of 10")
        return None

    remaining = amount
    dispensed: dict[int, int] = {}
    for note in DENOMINATIONS:
        count = remaining // note
        if count > 0:
            dispensed[note] = count
            remaining -= count * note
    return dispensed


def dispense_from_stock(amount: int) -> dict[int, int] | None:
    """Task 2: Dispense from available stock; reduce stock only if exact amount fits."""
    if amount <= 0 or amount % 10 != 0:
        print("Cannot pay exactly")
        return None

    remaining = amount
    tentative: dict[int, int] = {}

    for note in DENOMINATIONS:
        needed = remaining // note
        available = stock.get(note, 0)
        take = needed if needed < available else available
        if take > 0:
            tentative[note] = take
            remaining -= take * note

    if remaining != 0:
        print("Cannot pay exactly")
        return None

    for note, count in tentative.items():
        stock[note] -= count
    return tentative


def average_wait(service_minutes: list[int]) -> float:
    """Task 3: Return average waiting time in minutes for customers in given order."""
    if not service_minutes:
        return 0.0

    total_wait = 0
    elapsed = 0
    for minutes in service_minutes:
        total_wait += elapsed
        elapsed += minutes
    return total_wait / len(service_minutes)


def shortest_first_order(service_minutes: list[int]) -> list[int]:
    """Task 3: Return customer service times ordered shortest-first."""
    return sorted(service_minutes)


def run_builtin_tests() -> None:
    """Run all Session 26 verification cases from Tasks 1, 2, and 3."""
    print("=== Task 1: dispense_notes(amount) ===")
    for amt in (1280, 3770, 135):
        res = dispense_notes(amt)
        if res is not None:
            print(f"₹{amt} -> {res}")

    print("\n=== Task 2: dispense_from_stock(amount) ===")
    stock.clear()
    stock.update(DEFAULT_STOCK)
    print("Initial stock:", stock)
    for amt in (2500, 8000):
        res = dispense_from_stock(amt)
        print(f"Withdraw ₹{amt} -> {res}")
        print("Stock after   :", stock)

    print("\n=== Task 3: average_wait vs. shortest_first_order ===")
    sample = [15, 3, 8, 6, 12]
    sf_order = shortest_first_order(sample)
    print(f"FCFS order           : {sample} -> avg wait = {average_wait(sample):.2f} min")
    print(f"Shortest-first order : {sf_order} -> avg wait = {average_wait(sf_order):.2f} min")


def main() -> None:
    """Task 4: Interactive menu with validation for letters and negative numbers."""
    while True:
        print("\n--- Co-op Bank Counter Menu (Session 26) ---")
        print("1. Withdraw cash from stock")
        print("2. Compare waiting times (FCFS vs. shortest-first)")
        print("3. Run Tasks 1-3 test cases")
        print("4. Show current stock")
        print("0. Exit")

        choice = input("Choose an option (0-4): ").strip()

        if choice == "0":
            print("Exiting Co-op Bank Counter.")
            break

        elif choice == "1":
            raw = input("Enter withdrawal amount (₹): ").strip()
            try:
                amount = int(raw)
            except ValueError:
                print("Invalid entry: please enter a whole number.")
                continue
            if amount <= 0:
                print("Invalid entry: amount must be positive.")
                continue
            dispensed = dispense_from_stock(amount)
            if dispensed is not None:
                print(f"Dispensed ₹{amount}: {dispensed}")
            print("Current stock:", stock)

        elif choice == "2":
            raw = input("Enter service minutes (comma-separated): ").strip()
            if not raw:
                print("Invalid entry: please enter at least one number.")
                continue
            minutes_list: list[int] = []
            valid = True
            for piece in raw.split(","):
                token = piece.strip()
                try:
                    val = int(token)
                except ValueError:
                    print(f"Invalid entry: '{token}' is not a valid number.")
                    valid = False
                    break
                if val < 0:
                    print(f"Invalid entry: negative service time ({val}) is not allowed.")
                    valid = False
                    break
                minutes_list.append(val)
            if not valid:
                continue

            sf_order = shortest_first_order(minutes_list)
            print(f"FCFS ({minutes_list})           -> avg wait = {average_wait(minutes_list):.2f} min")
            print(f"Shortest-first ({sf_order}) -> avg wait = {average_wait(sf_order):.2f} min")

        elif choice == "3":
            run_builtin_tests()

        elif choice == "4":
            print("Current stock:", stock)

        else:
            print("Invalid option. Please choose 0-4.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# === Task 1: dispense_notes(amount) ===
# ₹1280 -> {500: 2, 200: 1, 50: 1, 20: 1, 10: 1}
# ₹3770 -> {500: 7, 200: 1, 50: 1, 20: 1}
# ₹135  -> Amount must be a multiple of 10
#
# === Task 2: dispense_from_stock(amount) ===
# Initial stock: {500: 4, 200: 6, 100: 10, 50: 10, 20: 5, 10: 5}
# Withdraw ₹2500 -> {500: 4, 200: 2, 100: 1}
# Stock after   : {500: 0, 200: 4, 100: 9, 50: 10, 20: 5, 10: 5}
# Withdraw ₹8000 -> Cannot pay exactly -> None
# Stock after   : {500: 0, 200: 4, 100: 9, 50: 10, 20: 5, 10: 5}
#
# === Task 3: average_wait vs. shortest_first_order ===
# FCFS order           : [15, 3, 8, 6, 12] -> avg wait = 18.20 min
# Shortest-first order : [3, 6, 8, 12, 15] -> avg wait = 11.60 min
#
# === Task 4: Menu Validation & Interactive Run ===
# Withdraw 'abc'     -> Invalid entry: please enter a whole number.
# Withdraw -500      -> Invalid entry: amount must be positive.
# Withdraw ₹1000     -> Dispensed ₹1000: {200: 4, 100: 2}
# Wait '10, abc'     -> Invalid entry: 'abc' is not a valid number.
# Wait '10, -4'      -> Invalid entry: negative service time (-4) is not allowed.

