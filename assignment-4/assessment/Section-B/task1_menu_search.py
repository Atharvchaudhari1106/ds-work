"""Section B — Task 1: Restaurant Menu Search (Python • DSA • M1-A1).

Stores a restaurant's menu (10 items with name and price) in a list and lets
the user search for an item by name using manual linear search (without using
Python's built-in `in` shortcut for the core search logic).
"""

import sys

MENU_ITEMS: list[tuple[str, float]] = [
    ("Margherita Pizza", 249.0),
    ("Paneer Tikka Roll", 179.0),
    ("Veg Hakka Noodles", 199.0),
    ("Butter Chicken Bowl", 329.0),
    ("Masala Dosa", 129.0),
    ("Cheese Garlic Bread", 149.0),
    ("Tandoori Momos", 169.0),
    ("Hyderabadi Veg Biryani", 279.0),
    ("Cold Coffee", 119.0),
    ("Chocolate Brownie", 139.0),
]


def linear_search_menu(
    menu: list[tuple[str, float]],
    target_name: str,
) -> tuple[str, float] | None:
    """Return matching (item_name, price) via linear search, or None if absent.

    Core logic explicitly scans index-by-index without using `in`.
    """
    normalized_target = target_name.strip().lower()
    if not normalized_target:
        return None

    index = 0
    while index < len(menu):
        item_name, price = menu[index]
        if item_name.lower() == normalized_target:
            return (item_name, price)
        index += 1

    return None


def search_and_report(menu: list[tuple[str, float]], query: str) -> None:
    """Search for `query` in `menu` and print its price or a clear not-found message."""
    result = linear_search_menu(menu, query)
    if result is not None:
        item_name, price = result
        print(f"Found: {item_name} — Price: ₹{price:.2f}")
    else:
        print(f"Item '{query.strip()}' was not found on the menu.")


def run_demo() -> None:
    """Demonstrate Task 1 searches (found and not found)."""
    print("=== Section B — Task 1: Restaurant Menu Search ===")
    print("Menu Items:")
    idx = 1
    while idx <= len(MENU_ITEMS):
        name, price = MENU_ITEMS[idx - 1]
        print(f"  {idx:>2}. {name:<25} ₹{price:.2f}")
        idx += 1

    print("\n--- Sample Lookups ---")
    for sample_query in ("Masala Dosa", "butter chicken bowl", "Sushi Platter"):
        print(f"Search query: '{sample_query}'")
        search_and_report(MENU_ITEMS, sample_query)


def main() -> None:
    """Prompt the user to search for a menu item by name."""
    if "--demo" in sys.argv:
        run_demo()
        return

    print("=== Section B — Task 1: Restaurant Menu Search ===")
    print("Available items:", len(MENU_ITEMS))
    idx = 0
    while idx < len(MENU_ITEMS):
        name, _ = MENU_ITEMS[idx]
        print(f"  - {name}")
        idx += 1

    query = input("\nEnter menu item name to search: ")
    search_and_report(MENU_ITEMS, query)


if __name__ == "__main__":
    main()
