"""Bus Route Linked List Operations (Session 20: Linked List Operations).

Extends Session 19's Node and BusRoute with:
1. insert_stop(position, stop_name) — 1-based insertion with bounds checking
2. delete_stop(stop_name) — remove head, middle, or tail node ('Stop not found' if absent)
3. reverse_route() — in-place reversal using previous, current, next_node
4. Menu and verification runs
"""


class Node:
    """Singly linked list node representing one bus stop."""

    def __init__(self, stop_name: str) -> None:
        self.stop_name = stop_name
        self.next: "Node | None" = None


class BusRoute:
    """Singly linked list of bus stops starting at head."""

    def __init__(self) -> None:
        self.head: Node | None = None

    def add_stop(self, stop_name: str) -> None:
        """Add a new stop node at the end by walking to the last node."""
        new_node = Node(stop_name)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def display_route(self) -> None:
        """Print stops as 'A -> B -> C -> END', or 'No stops yet' if empty."""
        if self.head is None:
            print("No stops yet")
            return

        current = self.head
        while current is not None:
            print(current.stop_name, end=" -> ")
            current = current.next
        print("END")

    def count_stops(self) -> int:
        """Return the number of stop nodes (0 if empty)."""
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count

    def find_stop(self, stop_name: str) -> int:
        """Return 1-based position (case-insensitive) via pointer walk, or -1."""
        target = stop_name.strip().lower()
        pos = 1
        current = self.head
        while current is not None:
            if current.stop_name.lower() == target:
                return pos
            current = current.next
            pos += 1
        return -1

    def insert_stop(self, position: int, stop_name: str) -> bool:
        """Task 1: Insert stop_name at 1-based position (1..count+1)."""
        total = self.count_stops()
        if position < 1 or position > total + 1:
            print("Invalid position")
            return False

        new_node = Node(stop_name)
        if position == 1:
            new_node.next = self.head
            self.head = new_node
            return True

        current = self.head
        for _ in range(position - 2):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        return True

    def delete_stop(self, stop_name: str) -> bool:
        """Task 2: Delete first node matching stop_name; print 'Stop not found' if absent."""
        if self.head is None:
            print("Stop not found")
            return False

        target = stop_name.strip().lower()
        if self.head.stop_name.lower() == target:
            self.head = self.head.next
            return True

        previous = self.head
        current = self.head.next
        while current is not None:
            if current.stop_name.lower() == target:
                previous.next = current.next
                return True
            previous = current
            current = current.next

        print("Stop not found")
        return False

    def reverse_route(self) -> None:
        """Task 3: Reverse the linked list in place using previous, current, next_node."""
        previous = None
        current = self.head
        while current is not None:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node
        self.head = previous


def build_six_stop_route() -> BusRoute:
    """Create a 6-stop Ahmedabad sample route."""
    route = BusRoute()
    for stop in ("Kalupur", "Lal Darwaja", "Paldi", "Nehrunagar", "Shivranjani", "Iskcon"):
        route.add_stop(stop)
    return route


def run_tasks_1_to_3_tests() -> None:
    """Run all Session 20 verification tests for Tasks 1, 2, and 3."""
    print("=== Task 1: insert_stop on 6-stop route ===")
    r1 = build_six_stop_route()
    r1.display_route()
    print("Insert 'Geeta Mandir' at pos 1:")
    r1.insert_stop(1, "Geeta Mandir")
    r1.display_route()
    print("Insert 'Vasna' at pos 3:")
    r1.insert_stop(3, "Vasna")
    r1.display_route()
    last_pos = r1.count_stops() + 1
    print(f"Insert 'Bopal' at last position ({last_pos}):")
    r1.insert_stop(last_pos, "Bopal")
    r1.display_route()
    print("Insert 'Invalid' at pos 99:")
    r1.insert_stop(99, "Invalid")

    print("\n=== Task 2: delete_stop (head, middle, last, missing) ===")
    r2 = build_six_stop_route()
    r2.display_route()
    print("Delete head ('Kalupur'):")
    r2.delete_stop("Kalupur")
    r2.display_route()
    print("Delete middle ('Nehrunagar'):")
    r2.delete_stop("Nehrunagar")
    r2.display_route()
    print("Delete last ('Iskcon'):")
    r2.delete_stop("Iskcon")
    r2.display_route()
    print("Delete missing ('Gandhinagar'):")
    r2.delete_stop("Gandhinagar")
    r2.display_route()

    print("\n=== Task 3: reverse_route (6-stop & 1-stop) ===")
    r3 = build_six_stop_route()
    print("6-stop before:")
    r3.display_route()
    r3.reverse_route()
    print("6-stop after:")
    r3.display_route()

    r_single = BusRoute()
    r_single.add_stop("Kalupur")
    print("1-stop before:")
    r_single.display_route()
    r_single.reverse_route()
    print("1-stop after:")
    r_single.display_route()


def main() -> None:
    """Task 4: Interactive menu with insert, delete, reverse, and test suite."""
    route = BusRoute()

    while True:
        print("\n--- Ahmedabad Bus Route Menu (Session 20) ---")
        print("1. Add stop")
        print("2. Show route")
        print("3. Count stops")
        print("4. Find stop")
        print("5. Insert stop at position")
        print("6. Delete stop by name")
        print("7. Reverse route")
        print("8. Run Tasks 1-3 tests")
        print("0. Exit")

        choice = input("Choose an option (0-8): ").strip()

        if choice == "0":
            print("Exiting Bus Route Manager.")
            break
        elif choice == "1":
            stop_name = input("Enter stop name: ").strip()
            if not stop_name:
                print("Stop name cannot be empty.")
                continue
            route.add_stop(stop_name)
            print(f"Added stop: {stop_name}")
        elif choice == "2":
            route.display_route()
        elif choice == "3":
            print(f"Total stops: {route.count_stops()}")
        elif choice == "4":
            stop_name = input("Enter stop name to find: ").strip()
            pos = route.find_stop(stop_name)
            print(f"'{stop_name}' found at position {pos}" if pos != -1 else f"'{stop_name}' not found (-1)")
        elif choice == "5":
            pos = int(input("Enter position (1-based): ").strip())
            stop_name = input("Enter stop name: ").strip()
            if route.insert_stop(pos, stop_name):
                print(f"Inserted '{stop_name}' at position {pos}")
                route.display_route()
        elif choice == "6":
            stop_name = input("Enter stop name to delete: ").strip()
            if route.delete_stop(stop_name):
                print(f"Deleted '{stop_name}'")
            route.display_route()
        elif choice == "7":
            route.reverse_route()
            print("Route reversed:")
            route.display_route()
        elif choice == "8":
            run_tasks_1_to_3_tests()
        else:
            print("Invalid option. Please choose 0-8.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# === Task 1: insert_stop on 6-stop route ===
# Insert pos 1 ('Geeta Mandir'): Geeta Mandir -> Kalupur -> Lal Darwaja -> Paldi -> Nehrunagar -> Shivranjani -> Iskcon -> END
# Insert pos 3 ('Vasna')       : Geeta Mandir -> Kalupur -> Vasna -> Lal Darwaja -> Paldi -> Nehrunagar -> Shivranjani -> Iskcon -> END
# Insert pos 9 ('Bopal')       : Geeta Mandir -> Kalupur -> Vasna -> Lal Darwaja -> Paldi -> Nehrunagar -> Shivranjani -> Iskcon -> Bopal -> END
# Insert pos 99                : Invalid position
#
# === Task 2: delete_stop (head, middle, last, missing) ===
# Delete head ('Kalupur')      : Lal Darwaja -> Paldi -> Nehrunagar -> Shivranjani -> Iskcon -> END
# Delete middle ('Nehrunagar') : Lal Darwaja -> Paldi -> Shivranjani -> Iskcon -> END
# Delete last ('Iskcon')       : Lal Darwaja -> Paldi -> Shivranjani -> END
# Delete missing ('Gandhinagar'): Stop not found
#
# === Task 3: reverse_route (6-stop & 1-stop) ===
# 6-stop before: Kalupur -> Lal Darwaja -> Paldi -> Nehrunagar -> Shivranjani -> Iskcon -> END
# 6-stop after : Iskcon -> Shivranjani -> Nehrunagar -> Paldi -> Lal Darwaja -> Kalupur -> END
# 1-stop before: Kalupur -> END
# 1-stop after : Kalupur -> END
#
# === Task 4 Interactive Script Final Display ===
# 6-stop -> insert 'Maninagar' at pos 2 -> delete first ('Kalupur') -> delete last ('Iskcon') -> reverse:
# Route reversed:
# Shivranjani -> Nehrunagar -> Paldi -> Lal Darwaja -> Maninagar -> END

