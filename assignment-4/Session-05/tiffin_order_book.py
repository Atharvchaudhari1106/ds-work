"""Tiffin Order Book (Session 5: List Patterns - Common Problems).

Extends Session 4 with common list pattern functions built manually with loops:
1. highest_and_lowest(orders)
2. reverse_orders(orders)
3. remove_duplicate_customers(orders)
"""

import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def print_orders(orders: list[list]) -> None:
    """Print all orders numbered from 1 using a for loop."""
    if not orders:
        print("No orders in the book.")
        return
    for idx, order in enumerate(orders, start=1):
        customer, thali_type, amount = order
        print(f"{idx}. {customer} - {thali_type} (₹{amount})")


def parse_positive_int(raw: str) -> int | None:
    """Parse a non-negative integer string without try/except."""
    cleaned = raw.strip()
    if cleaned.isdigit():
        return int(cleaned)
    return None


def highest_and_lowest(orders: list[list]) -> tuple[list | None, list | None]:
    """Task 1: Return (highest_order, lowest_order) in one loop; ties keep first."""
    if not orders:
        return None, None

    highest = orders[0]
    lowest = orders[0]
    for order in orders[1:]:
        if order[2] > highest[2]:
            highest = order
        if order[2] < lowest[2]:
            lowest = order
    return highest, lowest


def reverse_orders(orders: list[list]) -> list[list]:
    """Task 2: Return a new list with latest order first using a loop."""
    reversed_list: list[list] = []
    for idx in range(len(orders) - 1, -1, -1):
        reversed_list.append(orders[idx])
    return reversed_list


def remove_duplicate_customers(orders: list[list]) -> list[list]:
    """Task 3: Keep only the first order per customer without set or dict."""
    unique_orders: list[list] = []
    seen_customers: list[str] = []

    for order in orders:
        customer_key = order[0].lower()
        already_seen = False
        for seen in seen_customers:
            if seen == customer_key:
                already_seen = True
                break
        if not already_seen:
            seen_customers.append(customer_key)
            unique_orders.append(order)

    return unique_orders


def main() -> None:
    """Run Session 5 menu supporting CRUD operations and list pattern tasks."""
    # 10 orders with duplicate customers (Meena x2, Hetal x3) and ₹220 tie
    orders: list[list] = [
        ["Aarav", "Regular Thali", 120],
        ["Meena", "Special Thali", 220],
        ["Hetal", "Gujarati Thali", 150],
        ["Chirag", "Mini Thali", 90],
        ["Meena", "Deluxe Thali", 180],
        ["Hetal", "Punjabi Thali", 220],
        ["Bhavna", "Jain Thali", 140],
        ["Rohan", "Regular Thali", 110],
        ["Hetal", "Mini Thali", 100],
        ["Vikram", "Deluxe Thali", 190],
    ]

    print("=== Initial Orders (10) ===")
    print_orders(orders)

    while True:
        print("\n--- Tiffin Order Book Menu (Session 5) ---")
        print("1. Add order at end (append)")
        print("2. Insert order at position (insert)")
        print("3. Update order amount by customer name")
        print("4. Delete order by position (pop)")
        print("5. Delete order by customer name (remove)")
        print("6. Highest and lowest amount orders")
        print("7. Reverse orders (latest first)")
        print("8. Remove duplicate customers (keep first)")
        print("0. Exit")

        choice = input("Choose an option (0-8): ").strip()

        if choice == "0":
            print("Exiting Tiffin Order Book.")
            break

        elif choice == "1":
            customer = input("Customer name: ").strip()
            thali_type = input("Thali type: ").strip()
            amount = parse_positive_int(input("Amount in ₹: "))
            if amount is None:
                print("Invalid amount.")
                continue
            orders.append([customer, thali_type, amount])
            print("Updated orders:", orders)

        elif choice == "2":
            pos = parse_positive_int(input(f"Position (1 to {len(orders) + 1}): "))
            if pos is None or not (1 <= pos <= len(orders) + 1):
                print("Order not found")
                continue
            customer = input("Customer name: ").strip()
            thali_type = input("Thali type: ").strip()
            amount = parse_positive_int(input("Amount in ₹: "))
            if amount is None:
                print("Invalid amount.")
                continue
            orders.insert(pos - 1, [customer, thali_type, amount])
            print("Updated orders:", orders)

        elif choice == "3":
            target_name = input("Customer name to update: ").strip()
            new_amount = parse_positive_int(input("New amount in ₹: "))
            if new_amount is None:
                print("Invalid amount.")
                continue
            found = False
            for order in orders:
                if order[0].lower() == target_name.lower():
                    order[2] = new_amount
                    found = True
                    break
            if found:
                print("Updated orders:", orders)
            else:
                print("Order not found")

        elif choice == "4":
            pos = parse_positive_int(input(f"Position to delete (1 to {len(orders)}): "))
            if pos is not None and 1 <= pos <= len(orders):
                removed = orders.pop(pos - 1)
                print(f"Removed: {removed}")
                print("Updated orders:", orders)
            else:
                print("Order not found")

        elif choice == "5":
            target_name = input("Customer name to delete: ").strip()
            matched_order = None
            for order in orders:
                if order[0].lower() == target_name.lower():
                    matched_order = order
                    break
            if matched_order is not None:
                orders.remove(matched_order)
                print(f"Removed: {matched_order}")
                print("Updated orders:", orders)
            else:
                print("Order not found")

        elif choice == "6":
            highest, lowest = highest_and_lowest(orders)
            print("Highest order:", highest)
            print("Lowest order :", lowest)

        elif choice == "7":
            reversed_list = reverse_orders(orders)
            print("Reversed orders (latest first):", reversed_list)
            print("Original orders (unchanged)    :", orders)

        elif choice == "8":
            deduped = remove_duplicate_customers(orders)
            print("Orders without duplicate customers:", deduped)

        else:
            print("Invalid option. Please choose 0-8.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4 on 10 orders with duplicate customers & ₹220 tie)
# ==============================================================================
# Option 6 — highest_and_lowest(orders):
# Highest order: ['Meena', 'Special Thali', 220]
# Lowest order : ['Chirag', 'Mini Thali', 90]
#
# Option 7 — reverse_orders(orders) on 10 orders:
# Reversed orders (latest first): [['Vikram', 'Deluxe Thali', 190], ['Hetal', 'Mini Thali', 100], ['Rohan', 'Regular Thali', 110], ['Bhavna', 'Jain Thali', 140], ['Hetal', 'Punjabi Thali', 220], ['Meena', 'Deluxe Thali', 180], ['Chirag', 'Mini Thali', 90], ['Hetal', 'Gujarati Thali', 150], ['Meena', 'Special Thali', 220], ['Aarav', 'Regular Thali', 120]]
# Original orders (unchanged)    : [['Aarav', 'Regular Thali', 120], ['Meena', 'Special Thali', 220], ['Hetal', 'Gujarati Thali', 150], ['Chirag', 'Mini Thali', 90], ['Meena', 'Deluxe Thali', 180], ['Hetal', 'Punjabi Thali', 220], ['Bhavna', 'Jain Thali', 140], ['Rohan', 'Regular Thali', 110], ['Hetal', 'Mini Thali', 100], ['Vikram', 'Deluxe Thali', 190]]
#
# Option 8 — remove_duplicate_customers(orders) on 10 orders (Meena x2, Hetal x3):
# Orders without duplicate customers: [['Aarav', 'Regular Thali', 120], ['Meena', 'Special Thali', 220], ['Hetal', 'Gujarati Thali', 150], ['Chirag', 'Mini Thali', 90], ['Bhavna', 'Jain Thali', 140], ['Rohan', 'Regular Thali', 110], ['Vikram', 'Deluxe Thali', 190]]
#
# Option 7 — reverse_orders(orders) on 9 orders (after deleting position 10):
# Reversed orders (latest first): [['Hetal', 'Mini Thali', 100], ['Rohan', 'Regular Thali', 110], ['Bhavna', 'Jain Thali', 140], ['Hetal', 'Punjabi Thali', 220], ['Meena', 'Deluxe Thali', 180], ['Chirag', 'Mini Thali', 90], ['Hetal', 'Gujarati Thali', 150], ['Meena', 'Special Thali', 220], ['Aarav', 'Regular Thali', 120]]
# Original orders (unchanged)    : [['Aarav', 'Regular Thali', 120], ['Meena', 'Special Thali', 220], ['Hetal', 'Gujarati Thali', 150], ['Chirag', 'Mini Thali', 90], ['Meena', 'Deluxe Thali', 180], ['Hetal', 'Punjabi Thali', 220], ['Bhavna', 'Jain Thali', 140], ['Rohan', 'Regular Thali', 110], ['Hetal', 'Mini Thali', 100]]

