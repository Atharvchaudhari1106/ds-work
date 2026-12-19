"""Section B — Task 2: Order Frequency Tracker (Python • DSA • M1-A1).

Reads a list of restaurant names (one per order placed today), counts
occurrences using a dictionary, prints restaurants sorted highest-first, and
separately prints the single most-ordered-from restaurant.
"""

TODAY_ORDERS: list[str] = [
    "Spice Route",
    "Pizza Hub",
    "Dosa Plaza",
    "Spice Route",
    "Biryani House",
    "Pizza Hub",
    "Spice Route",
    "Wok Express",
    "Dosa Plaza",
    "Spice Route",
    "Biryani House",
    "Pizza Hub",
    "Spice Route",
    "Tandoor Tales",
]


def count_restaurant_orders(orders: list[str]) -> dict[str, int]:
    """Count how many times each restaurant appears in `orders` using a dict."""
    counts: dict[str, int] = {}
    for restaurant in orders:
        counts[restaurant] = counts.get(restaurant, 0) + 1
    return counts


def report_order_frequency(orders: list[str]) -> None:
    """Print sorted restaurant order frequencies and the single top restaurant."""
    print("=== Section B — Task 2: Order Frequency Tracker ===")
    print(f"Total orders placed today: {len(orders)}\n")

    if not orders:
        print("No orders recorded today.")
        return

    counts = count_restaurant_orders(orders)
    sorted_counts = sorted(
        counts.items(),
        key=lambda entry: (-entry[1], entry[0]),
    )

    print("Restaurant Order Counts (Highest First):")
    for rank, (restaurant, total) in enumerate(sorted_counts, start=1):
        label = "order" if total == 1 else "orders"
        print(f"  {rank}. {restaurant:<18} -> {total} {label}")

    top_restaurant, top_count = sorted_counts[0]
    print(f"\nMost-ordered-from restaurant: {top_restaurant} ({top_count} orders)")


def main() -> None:
    """Run Task 2 frequency report on today's order list."""
    report_order_frequency(TODAY_ORDERS)


if __name__ == "__main__":
    main()
