"""Tiffin Order Book (Session 4: Lists - Fundamentals).

Demonstrates Python list indexing, slicing, append(), insert(), updating
nested list items, pop(), and remove() without try/except.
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


def main() -> None:
    """Run Task 1 display/slicing and Tasks 2-4 interactive order menu."""
    # Task 1: 8 initial orders [customer, thali type, amount in ₹]
    orders: list[list] = [
        ["Aarav", "Regular Thali", 120],
        ["Bhavna", "Special Thali", 160],
        ["Chirag", "Jain Thali", 140],
        ["Meena", "Mini Thali", 100],
        ["Neha", "Deluxe Thali", 180],
        ["Rohan", "Regular Thali", 120],
        ["Sonal", "Gujarati Thali", 150],
        ["Vikram", "Punjabi Thali", 170],
    ]

    print("=== Initial Orders ===")
    print_orders(orders)

    print("\n=== Slicing Previews ===")
    print("First 3 orders:", orders[:3])
    print("Last 2 orders :", orders[-2:])
    print("Every 2nd order:", orders[::2])

    # Tasks 2-4: Interactive menu (option 0 exits; no try/except used)
    while True:
        print("\n--- Tiffin Order Book Menu ---")
        print("1. Add order at end (append)")
        print("2. Insert order at position (insert)")
        print("3. Update order amount by customer name")
        print("4. Delete order by position (pop)")
        print("5. Delete order by customer name (remove)")
        print("0. Exit")

        choice = input("Choose an option (0-5): ").strip()

        if choice == "0":
            print("Exiting Tiffin Order Book.")
            print("Final orders list:", orders)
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

        else:
            print("Invalid option. Please choose 0-5.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Final List After Task 4 Test Sequence (add Hetal, insert Jignesh at pos 2,
# update Meena to ₹150, delete pos 1, delete 'Zoya' -> Order not found, exit 0)
# ==============================================================================
# Final orders list:
# [
#     ['Jignesh', 'Special Thali', 175],
#     ['Bhavna', 'Special Thali', 160],
#     ['Chirag', 'Jain Thali', 140],
#     ['Meena', 'Mini Thali', 150],
#     ['Neha', 'Deluxe Thali', 180],
#     ['Rohan', 'Regular Thali', 120],
#     ['Sonal', 'Gujarati Thali', 150],
#     ['Vikram', 'Punjabi Thali', 170],
#     ['Hetal', 'Gujarati Thali', 160],
# ]

