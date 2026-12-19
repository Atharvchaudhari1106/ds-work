"""Canteen Orders & Hash Buckets (Session 10: Dictionary Fundamentals).

Implements:
1. Total bill calculation using dict.get() with missing-item reporting
2. Tiny 8-bucket hash table using sum(ord(ch)) % 8 and bucket-only lookup(name)
3. Manual item_tally(order_log) without collections.Counter and tie-aware top seller
"""

import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Task 1: Dictionary of 8 canteen items and prices in ₹
menu: dict[str, int] = {
    "Samosa": 20,
    "Chai": 15,
    "Vada Pav": 25,
    "Poha": 30,
    "Masala Maggi": 45,
    "Cold Coffee": 60,
    "Veg Sandwich": 50,
    "Idli Sambar": 40,
}

# Task 1 & 3: 20-item order_log ('Chai' x6, 'Samosa' x4, plus 1 unknown item 'Pizza')
order_log: list[str] = [
    "Chai", "Samosa", "Chai", "Vada Pav", "Poha",
    "Chai", "Masala Maggi", "Samosa", "Chai", "Veg Sandwich",
    "Vada Pav", "Chai", "Samosa", "Cold Coffee", "Pizza",
    "Poha", "Chai", "Samosa", "Masala Maggi", "Vada Pav",
]

# Task 2: Tiny hash table with 8 empty bucket lists
NUM_BUCKETS = 8
buckets: list[list[tuple[str, int]]] = [[] for _ in range(NUM_BUCKETS)]


def bucket_index(name: str) -> int:
    """Return sum of ord() of characters in name modulo 8."""
    total_ord = 0
    for ch in name:
        total_ord += ord(ch)
    return total_ord % NUM_BUCKETS


def populate_buckets() -> None:
    """Store each menu item as (name, price) in its hash bucket."""
    for bucket in buckets:
        bucket.clear()
    for item_name, price in menu.items():
        idx = bucket_index(item_name)
        buckets[idx].append((item_name, price))


def lookup(name: str) -> int | None:
    """Task 2: Search only the hashed bucket for name and print the bucket used."""
    idx = bucket_index(name)
    print(f"Checking bucket {idx} for '{name}'...")
    for item_name, price in buckets[idx]:
        if item_name == name:
            print(f"Found '{name}': ₹{price} (bucket {idx})")
            return price
    print(f"'{name}' not found on the menu (bucket {idx})")
    return None


def compute_total_bill() -> int:
    """Task 1: Compute the day's total using menu.get() and report unknown items."""
    total = 0
    for item_name in order_log:
        price = menu.get(item_name)
        if price is None:
            print(f"Unknown item: {item_name}")
        else:
            total += price
    print(f"Total bill for {len(order_log)} logged orders: ₹{total}")
    return total


def item_tally(orders: list[str]) -> dict[str, int]:
    """Task 3: Count occurrences of each item in orders without collections.Counter."""
    counts: dict[str, int] = {}
    for item_name in orders:
        counts[item_name] = counts.get(item_name, 0) + 1
    return counts


def show_tally_and_top_seller() -> None:
    """Task 3: Print tally dictionary and top-selling item(s) (prints all on tie)."""
    counts = item_tally(order_log)
    print("Item tally:")
    for item_name, count in counts.items():
        print(f"  {item_name}: {count}")

    if not counts:
        print("No orders to tally.")
        return

    max_count = 0
    for count in counts.values():
        if count > max_count:
            max_count = count

    top_items = [name for name, count in counts.items() if count == max_count]
    print(f"Top-selling item(s) ({max_count} orders): {', '.join(top_items)}")


def main() -> None:
    """Task 4: Interactive menu for canteen orders and hash-bucket lookup."""
    populate_buckets()

    while True:
        print("\n--- Canteen Orders Menu (Session 10) ---")
        print("1. Total bill")
        print("2. Tally and top seller")
        print("3. Look up an item price using bucket table")
        print("0. Exit")

        choice = input("Choose an option (0-3): ").strip()

        if choice == "0":
            print("Exiting Canteen Orders.")
            break
        elif choice == "1":
            compute_total_bill()
        elif choice == "2":
            show_tally_and_top_seller()
        elif choice == "3":
            item_name = input("Enter item name (e.g., Samosa, Chai, Pizza): ").strip()
            lookup(item_name)
        else:
            print("Invalid option. Please choose 0-3.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Menu Outputs (Tasks 1-4)
# ==============================================================================
# Option 1 — Total bill (20 logged orders):
# Unknown item: Pizza
# Total bill for 20 logged orders: ₹505
#
# Option 2 — Tally and top seller:
# Item tally:
#   Chai: 6
#   Samosa: 4
#   Vada Pav: 3
#   Poha: 2
#   Masala Maggi: 2
#   Veg Sandwich: 1
#   Cold Coffee: 1
#   Pizza: 1
# Top-selling item(s) (6 orders): Chai
#
# Option 3 — Hash-bucket lookup(name):
# Checking bucket 4 for 'Samosa'...
# Found 'Samosa': ₹20 (bucket 4)
#
# Checking bucket 5 for 'Chai'...
# Found 'Chai': ₹15 (bucket 5)
#
# Checking bucket 6 for 'Pizza'...
# 'Pizza' not found on the menu (bucket 6)

