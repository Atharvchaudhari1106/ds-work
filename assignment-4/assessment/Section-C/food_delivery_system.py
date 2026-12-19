"""Section C — Mini Capstone Project: Food Delivery Order Management System (M1-A1).

Console-based Food Delivery Order Management System combining:
- Dictionaries: restaurant menus (`restaurant -> list of (item, price)`), order lookup,
  restaurant frequency counts, and delivery zone adjacency-list graph
- Lists: menu items per restaurant, undo stack of processed orders, unroutable log
- Queues (`collections.deque`): FIFO pending order queue and BFS traversal queue
- Graph Traversal (BFS): verifies route existence from restaurant zone to customer
  zone before confirming an order, and finds the shortest delivery route
"""

from collections import deque
import sys


DEFAULT_MENUS: dict[str, list[tuple[str, float]]] = {
    "Spice Route": [
        ("Butter Chicken", 329.0),
        ("Paneer Tikka", 249.0),
        ("Garlic Naan", 59.0),
        ("Veg Biryani", 279.0),
    ],
    "Pizza Hub": [
        ("Margherita Pizza", 249.0),
        ("Pepperoni Feast", 349.0),
        ("Cheese Garlic Bread", 149.0),
        ("Cold Coffee", 119.0),
    ],
    "Dosa Plaza": [
        ("Masala Dosa", 129.0),
        ("Mysore Rava Dosa", 159.0),
        ("Idli Sambar", 99.0),
        ("Filter Coffee", 69.0),
    ],
}

DEFAULT_RESTAURANT_ZONES: dict[str, str] = {
    "Spice Route": "Zone-A",
    "Pizza Hub": "Zone-B",
    "Dosa Plaza": "Zone-C",
}

DEFAULT_ZONE_GRAPH: dict[str, list[str]] = {
    "Zone-A": ["Zone-B", "Zone-C"],
    "Zone-B": ["Zone-A", "Zone-D"],
    "Zone-C": ["Zone-A", "Zone-E"],
    "Zone-D": ["Zone-B", "Zone-E", "Zone-F"],
    "Zone-E": ["Zone-C", "Zone-D"],
    "Zone-F": ["Zone-D"],
    "Zone-G": ["Zone-H"],  # Disconnected island (unroutable from Zones A-F)
    "Zone-H": ["Zone-G"],
}


class FoodDeliverySystem:
    """Manages menus, route verification, FIFO order processing, undo, and reporting."""

    def __init__(
        self,
        menus: dict[str, list[tuple[str, float]]] | None = None,
        restaurant_zones: dict[str, str] | None = None,
        zone_graph: dict[str, list[str]] | None = None,
    ) -> None:
        self.menus: dict[str, list[tuple[str, float]]] = (
            {k: list(v) for k, v in menus.items()} if menus else {k: list(v) for k, v in DEFAULT_MENUS.items()}
        )
        self.restaurant_zones: dict[str, str] = (
            dict(restaurant_zones) if restaurant_zones else dict(DEFAULT_RESTAURANT_ZONES)
        )
        self.zone_graph: dict[str, list[str]] = (
            {k: list(v) for k, v in zone_graph.items()}
            if zone_graph
            else {k: list(v) for k, v in DEFAULT_ZONE_GRAPH.items()}
        )

        self.pending_queue: deque[dict[str, object]] = deque()
        self.undo_stack: list[dict[str, object]] = []
        self.orders_by_id: dict[str, dict[str, object]] = {}
        self.restaurant_order_counts: dict[str, int] = {}
        self.unroutable_orders: list[dict[str, object]] = []
        self._next_order_num = 101

    def _find_restaurant_key(self, name: str) -> str | None:
        """Resolve a restaurant name case-insensitively."""
        target = name.strip().lower()
        for key in self.menus:
            if key.lower() == target:
                return key
        return None

    def _find_zone_key(self, zone: str) -> str | None:
        """Resolve a zone name case-insensitively."""
        target = zone.strip().lower()
        for key in self.zone_graph:
            if key.lower() == target:
                return key
        return None

    def find_delivery_route_bfs(self, start_zone: str, target_zone: str) -> list[str] | None:
        """Return shortest chain of zones from start_zone to target_zone using BFS, or None."""
        start = self._find_zone_key(start_zone)
        target = self._find_zone_key(target_zone)
        if start is None or target is None:
            return None
        if start == target:
            return [start]

        queue: deque[str] = deque([start])
        visited: set[str] = {start}
        parent: dict[str, str | None] = {start: None}

        while queue:
            current = queue.popleft()
            for neighbor in self.zone_graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = current
                    if neighbor == target:
                        path: list[str] = []
                        node: str | None = target
                        while node is not None:
                            path.append(node)
                            node = parent[node]
                        path.reverse()
                        return path
                    queue.append(neighbor)

        return None

    def view_menus(self, restaurant_name: str | None = None) -> None:
        """Display menu items (item, price) for one restaurant or all restaurants."""
        if restaurant_name:
            key = self._find_restaurant_key(restaurant_name)
            if key is None:
                print(f"Restaurant '{restaurant_name}' not found.")
                return
            restaurants = [key]
        else:
            restaurants = list(self.menus.keys())

        print("\n--- Restaurant Menus ---")
        for rest in restaurants:
            zone = self.restaurant_zones.get(rest, "Unknown")
            print(f"\n{rest} ({zone}):")
            for idx, (item, price) in enumerate(self.menus[rest], start=1):
                print(f"  {idx}. {item:<22} ₹{price:.2f}")

    def place_order(
        self,
        customer_name: str,
        restaurant_name: str,
        item_name: str,
        customer_zone: str,
    ) -> dict[str, object] | None:
        """Validate menu item and BFS route before confirming and queuing the order."""
        rest_key = self._find_restaurant_key(restaurant_name)
        if rest_key is None:
            print(f"Order rejected: Restaurant '{restaurant_name}' does not exist.")
            return None

        matched_item: tuple[str, float] | None = None
        target_item = item_name.strip().lower()
        for item, price in self.menus[rest_key]:
            if item.lower() == target_item:
                matched_item = (item, price)
                break

        if matched_item is None:
            print(f"Order rejected: '{item_name}' is not on {rest_key}'s menu.")
            return None

        order_id = f"ORD-{self._next_order_num}"
        self._next_order_num += 1
        rest_zone = self.restaurant_zones[rest_key]
        route = self.find_delivery_route_bfs(rest_zone, customer_zone)

        if route is None:
            rejected_record: dict[str, object] = {
                "order_id": order_id,
                "customer": customer_name.strip(),
                "restaurant": rest_key,
                "item": matched_item[0],
                "price": matched_item[1],
                "from_zone": rest_zone,
                "to_zone": customer_zone.strip(),
                "status": "Unroutable (Rejected)",
                "route": None,
            }
            self.orders_by_id[order_id] = rejected_record
            self.unroutable_orders.append(rejected_record)
            print(
                f"[{order_id}] Could NOT route order from {rest_key} ({rest_zone}) "
                f"to '{customer_zone}'. Order not confirmed."
            )
            return None

        order: dict[str, object] = {
            "order_id": order_id,
            "customer": customer_name.strip(),
            "restaurant": rest_key,
            "item": matched_item[0],
            "price": matched_item[1],
            "from_zone": rest_zone,
            "to_zone": route[-1],
            "status": "Pending",
            "route": route,
        }
        self.pending_queue.append(order)
        self.orders_by_id[order_id] = order
        self.restaurant_order_counts[rest_key] = self.restaurant_order_counts.get(rest_key, 0) + 1

        print(
            f"[{order_id}] Order confirmed: {matched_item[0]} (₹{matched_item[1]:.2f}) "
            f"from {rest_key} for {order['customer']} | Route: {' -> '.join(route)}"
        )
        return order

    def process_next_order(self) -> dict[str, object] | None:
        """Process the earliest pending order (FIFO) and log it on the undo stack."""
        if not self.pending_queue:
            print("No pending orders in the queue.")
            return None

        order = self.pending_queue.popleft()
        order["status"] = "Delivered"
        self.undo_stack.append(order)
        print(
            f"[{order['order_id']}] Processed & marked Delivered: "
            f"{order['item']} from {order['restaurant']} for {order['customer']}."
        )
        return order

    def undo_last_processed_order(self) -> dict[str, object] | None:
        """Undo the most recently processed order and return it to the queue front."""
        if not self.undo_stack:
            print("No processed orders available to undo.")
            return None

        order = self.undo_stack.pop()
        order["status"] = "Pending"
        self.pending_queue.appendleft(order)
        print(
            f"[{order['order_id']}] Undo successful: status reverted to Pending "
            f"and returned to front of queue."
        )
        return order

    def track_order_status(self, order_id: str | None = None) -> None:
        """Show status for a specific order ID, or summary of all tracked orders."""
        if order_id:
            record = self.orders_by_id.get(order_id.strip().upper())
            if record is None:
                print(f"Order '{order_id}' not found.")
                return
            route_text = " -> ".join(record["route"]) if record["route"] else "No route"
            print(
                f"{record['order_id']} | {record['customer']} | {record['restaurant']} "
                f"({record['item']}, ₹{record['price']:.2f}) | Status: {record['status']} "
                f"| Route: {route_text}"
            )
            return

        if not self.orders_by_id:
            print("No orders have been placed yet.")
            return

        print("\n--- All Order Statuses ---")
        for record in self.orders_by_id.values():
            print(
                f"  {record['order_id']}: {record['customer']} — {record['item']} "
                f"({record['restaurant']}) -> {record['status']}"
            )

    def generate_session_report(self) -> None:
        """Print end-of-session summary: processed count, top restaurant, unroutable orders."""
        total_processed = len(self.undo_stack)
        print("\n====================================================")
        print("           END-OF-SESSION DELIVERY REPORT           ")
        print("====================================================")
        print(f"Total orders processed (Delivered): {total_processed}")
        print(f"Orders still pending in queue     : {len(self.pending_queue)}")

        if self.restaurant_order_counts:
            top_restaurant, top_count = max(
                self.restaurant_order_counts.items(),
                key=lambda item: item[1],
            )
            print(f"Most-ordered restaurant           : {top_restaurant} ({top_count} orders)")
        else:
            print("Most-ordered restaurant           : None")

        if self.unroutable_orders:
            print(f"Unroutable orders ({len(self.unroutable_orders)}):")
            for rec in self.unroutable_orders:
                print(
                    f"  - {rec['order_id']}: {rec['customer']} ordered {rec['item']} "
                    f"from {rec['restaurant']} ({rec['from_zone']} -> {rec['to_zone']})"
                )
        else:
            print("Unroutable orders                 : None")
        print("====================================================")


def run_demo() -> None:
    """Run an automated walkthrough covering all Section C capstone features."""
    print("=== Section C — Mini Capstone Demo: Food Delivery Order Management System ===")
    system = FoodDeliverySystem()

    system.view_menus()

    print("\n--- Placing Orders (with BFS Route Verification) ---")
    system.place_order("Aarav", "Spice Route", "Butter Chicken", "Zone-F")
    system.place_order("Diya", "Pizza Hub", "Margherita Pizza", "Zone-E")
    system.place_order("Kabir", "Spice Route", "Veg Biryani", "Zone-C")
    system.place_order("Meera", "Dosa Plaza", "Masala Dosa", "Zone-H")  # Disconnected zone
    system.place_order("Riya", "Pizza Hub", "Cold Coffee", "Zone-X")    # Unknown zone

    print("\n--- Processing Orders in FIFO Order ---")
    system.process_next_order()
    system.process_next_order()

    print("\n--- Undoing Last Processed Order ---")
    system.undo_last_processed_order()

    print("\n--- Tracking Order Statuses ---")
    system.track_order_status("ORD-102")
    system.track_order_status()

    print("\n--- Re-processing Restored Order ---")
    system.process_next_order()

    print("\n--- Standalone Delivery Route Check (BFS) ---")
    route = system.find_delivery_route_bfs("Zone-A", "Zone-F")
    print("Shortest route Zone-A -> Zone-F:", " -> ".join(route) if route else "No route")
    blocked = system.find_delivery_route_bfs("Zone-A", "Zone-G")
    print("Shortest route Zone-A -> Zone-G:", " -> ".join(blocked) if blocked else "No route")

    system.generate_session_report()


def main() -> None:
    """Interactive console menu for the Food Delivery Order Management System."""
    if "--demo" in sys.argv:
        run_demo()
        return

    system = FoodDeliverySystem()

    while True:
        print("\n=== Food Delivery Order Management System (Section C) ===")
        print("1. View Restaurant Menus")
        print("2. Place Order")
        print("3. Process Next Order (FIFO)")
        print("4. Undo Last Processed Order")
        print("5. Track Order Status")
        print("6. Find Delivery Route (BFS)")
        print("7. Generate End-of-Session Report & Exit")
        print("8. Run Automated Demo")
        print("0. Exit Without Report")

        choice = input("Select an option (0-8): ").strip()

        if choice == "1":
            name = input("Restaurant name (leave blank for all): ").strip()
            system.view_menus(name or None)
        elif choice == "2":
            customer = input("Customer name: ").strip()
            restaurant = input("Restaurant name: ").strip()
            item = input("Menu item name: ").strip()
            zone = input("Customer delivery zone (e.g., Zone-D): ").strip()
            if customer and restaurant and item and zone:
                system.place_order(customer, restaurant, item, zone)
            else:
                print("All fields are required to place an order.")
        elif choice == "3":
            system.process_next_order()
        elif choice == "4":
            system.undo_last_processed_order()
        elif choice == "5":
            oid = input("Order ID (leave blank to view all): ").strip()
            system.track_order_status(oid or None)
        elif choice == "6":
            start = input("Start zone (e.g., Zone-A): ").strip()
            end = input("Target zone (e.g., Zone-F): ").strip()
            route = system.find_delivery_route_bfs(start, end)
            if route:
                print(f"Shortest delivery route ({len(route) - 1} hops): {' -> '.join(route)}")
            else:
                print(f"No delivery route exists between '{start}' and '{end}'.")
        elif choice == "7":
            system.generate_session_report()
            break
        elif choice == "8":
            run_demo()
        elif choice == "0":
            print("Exiting Food Delivery Order Management System.")
            break
        else:
            print("Invalid selection. Please enter a number from 0 to 8.")


if __name__ == "__main__":
    main()
