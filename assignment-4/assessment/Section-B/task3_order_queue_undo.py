"""Section B — Task 3: Order Queue with Undo (Python • DSA • M1-A1).

Processes incoming delivery orders in FIFO order using `collections.deque` as
they are marked 'delivered', and records each processed order on a stack so the
most recent delivery can be undone (pushed back to the front of the queue).
Prints both the queue and the undo-stack state after every operation.
"""

from collections import deque
import sys


class OrderQueueManager:
    """Manages pending FIFO delivery orders and an undo stack of processed orders."""

    def __init__(self) -> None:
        self.queue: deque[dict[str, str]] = deque()
        self.undo_stack: list[dict[str, str]] = []

    def print_state(self, action_label: str) -> None:
        """Print queue and undo-stack states after an operation."""
        queued_summary = [f"{o['order_id']}({o['status']})" for o in self.queue]
        stack_summary = [f"{o['order_id']}({o['status']})" for o in self.undo_stack]
        print(f"[{action_label}]")
        print(f"  Pending Queue (front -> back): {queued_summary}")
        print(f"  Undo Stack    (bottom -> top): {stack_summary}\n")

    def add_order(self, order_id: str, customer: str) -> None:
        """Add a new incoming order to the back of the FIFO queue."""
        order = {"order_id": order_id, "customer": customer, "status": "pending"}
        self.queue.append(order)
        print(f"Added order {order_id} for {customer}.")
        self.print_state(f"After add_order({order_id})")

    def process_next_order(self) -> dict[str, str] | None:
        """Pop the front order (FIFO), mark 'delivered', and push onto undo stack."""
        if not self.queue:
            print("No pending orders to process.")
            self.print_state("After process_next_order [empty]")
            return None

        order = self.queue.popleft()
        order["status"] = "delivered"
        self.undo_stack.append(order)
        print(f"Processed order {order['order_id']} ({order['customer']}) -> marked 'delivered'.")
        self.print_state(f"After process_next_order({order['order_id']})")
        return order

    def undo_last_processed_order(self) -> dict[str, str] | None:
        """Pop the last delivered order from the stack and restore it to queue front."""
        if not self.undo_stack:
            print("Nothing to undo — undo stack is empty.")
            self.print_state("After undo_last_processed_order [empty]")
            return None

        order = self.undo_stack.pop()
        order["status"] = "pending"
        self.queue.appendleft(order)
        print(f"Undid delivery of {order['order_id']} -> returned to front of queue.")
        self.print_state(f"After undo_last_processed_order({order['order_id']})")
        return order


def run_demo() -> None:
    """Demonstrate add, process (FIFO), and undo (LIFO back to front) operations."""
    print("=== Section B — Task 3: Order Queue with Undo ===\n")
    manager = OrderQueueManager()

    manager.add_order("ORD-101", "Aarav")
    manager.add_order("ORD-102", "Diya")
    manager.add_order("ORD-103", "Kabir")

    manager.process_next_order()
    manager.process_next_order()

    manager.undo_last_processed_order()

    manager.add_order("ORD-104", "Meera")
    manager.process_next_order()


def main() -> None:
    """Run scripted demo by default, or interactive menu with --interactive."""
    if "--interactive" not in sys.argv:
        run_demo()
        return

    manager = OrderQueueManager()
    while True:
        print("--- Order Queue Menu (Section B — Task 3) ---")
        print("1. Add order")
        print("2. Process next order")
        print("3. Undo last processed order")
        print("4. Run full demo")
        print("0. Exit")
        choice = input("Choose an option (0-4): ").strip()

        if choice == "0":
            print("Exiting Order Queue Manager.")
            break
        elif choice == "1":
            oid = input("Order ID (e.g., ORD-105): ").strip()
            cust = input("Customer name: ").strip()
            if oid and cust:
                manager.add_order(oid, cust)
            else:
                print("Order ID and customer name are required.\n")
        elif choice == "2":
            manager.process_next_order()
        elif choice == "3":
            manager.undo_last_processed_order()
        elif choice == "4":
            run_demo()
        else:
            print("Invalid choice. Select 0-4.\n")


if __name__ == "__main__":
    main()
