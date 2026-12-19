"""Bus Route Linked List (Session 19: Linked List Introduction).

Implements a singly linked list of Ahmedabad bus stops using Node and BusRoute:
1. add_stop(stop_name) — append node by walking to the tail
2. display_route() & count_stops() — traverse from head ('A -> B -> END' / 'No stops yet')
3. find_stop(stop_name) — 1-based case-insensitive pointer search (no list copy)
4. Interactive menu to build and query a route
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
        """Task 1: Add a new stop node at the end by walking to the last node."""
        new_node = Node(stop_name)
        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def display_route(self) -> None:
        """Task 2: Print stops as 'A -> B -> C -> END', or 'No stops yet' if empty."""
        if self.head is None:
            print("No stops yet")
            return

        current = self.head
        while current is not None:
            print(current.stop_name, end=" -> ")
            current = current.next
        print("END")

    def count_stops(self) -> int:
        """Task 2: Return the number of stop nodes (0 if empty)."""
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count

    def find_stop(self, stop_name: str) -> int:
        """Task 3: Return 1-based position (case-insensitive) via pointer walk, or -1."""
        target = stop_name.strip().lower()
        pos = 1
        current = self.head
        while current is not None:
            if current.stop_name.lower() == target:
                return pos
            current = current.next
            pos += 1
        return -1


def run_tasks_1_to_3_demo() -> None:
    """Demonstrate Tasks 1, 2, and 3 on empty and 5-stop Ahmedabad routes."""
    print("=== Empty Route Check ===")
    empty_route = BusRoute()
    empty_route.display_route()
    print("Empty count:", empty_route.count_stops())

    print("\n=== 5-Stop Ahmedabad Route ===")
    route = BusRoute()
    for stop in ("Kalupur", "Lal Darwaja", "Paldi", "Nehrunagar", "Iskcon"):
        route.add_stop(stop)

    print("Head stop       :", route.head.stop_name)
    print("Stop after head :", route.head.next.stop_name)
    route.display_route()
    print("Total stops     :", route.count_stops())

    print("\n=== Task 3: find_stop Tests ===")
    print("find_stop('kalupur') (first)  :", route.find_stop("kalupur"))
    print("find_stop('ISKCON') (last)    :", route.find_stop("ISKCON"))
    print("find_stop('Bopal') (missing)  :", route.find_stop("Bopal"))


def main() -> None:
    """Task 4: Interactive menu for building and searching a bus route."""
    route = BusRoute()

    while True:
        print("\n--- Ahmedabad Bus Route Menu (Session 19) ---")
        print("1. Add stop")
        print("2. Show route")
        print("3. Count stops")
        print("4. Find stop")
        print("5. Run Tasks 1-3 demo (empty & 5-stop route)")
        print("0. Exit")

        choice = input("Choose an option (0-5): ").strip()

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
            if pos != -1:
                print(f"'{stop_name}' found at position {pos}")
            else:
                print(f"'{stop_name}' not found (-1)")
        elif choice == "5":
            run_tasks_1_to_3_demo()
        else:
            print("Invalid option. Please choose 0-5.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Session Outputs (Tasks 1-4)
# ==============================================================================
# === Empty Route Check ===
# No stops yet
# Empty count: 0
#
# === 5-Stop Ahmedabad Route ===
# Head stop       : Kalupur
# Stop after head : Lal Darwaja
# Kalupur -> Lal Darwaja -> Paldi -> Nehrunagar -> Iskcon -> END
# Total stops     : 5
#
# === Task 3: find_stop Tests ===
# find_stop('kalupur') (first)  : 1
# find_stop('ISKCON') (last)    : 5
# find_stop('Bopal') (missing)  : -1
#
# === Task 4 Interactive Session (6-stop route & 2 lookups) ===
# Added stop: Kalupur
# Added stop: Lal Darwaja
# Added stop: Paldi
# Added stop: Nehrunagar
# Added stop: Shivranjani
# Added stop: Iskcon
# Kalupur -> Lal Darwaja -> Paldi -> Nehrunagar -> Shivranjani -> Iskcon -> END
# Total stops: 6
# 'Paldi' found at position 3
# 'Bopal' not found (-1)

