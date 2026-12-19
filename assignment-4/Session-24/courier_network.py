"""Gujarat Courier Network Traversals (Session 24: BFS & DFS).

Extends Session 23's courier network with graph traversal algorithms:
1. shortest_hops(start, goal) — BFS with deque & parent dict for shortest path
2. reachable_cities(start) — recursive DFS with visited set (no deque)
3. delivery_zones(start) — level-order BFS printing Zone 1, Zone 2, Zone 3...
4. count_regions() — connected component count across the network
"""

from collections import deque

network: dict[str, list[str]] = {}


def add_city(city: str) -> None:
    """Ensure city exists in the adjacency list even with no routes."""
    network.setdefault(city, [])


def add_route(city1: str, city2: str) -> None:
    """Add a bidirectional parcel route between city1 and city2 without duplicates."""
    network.setdefault(city1, [])
    network.setdefault(city2, [])
    if city1 != city2:
        if city2 not in network[city1]:
            network[city1].append(city2)
        if city1 not in network[city2]:
            network[city2].append(city1)


def add_one_way(from_city: str, to_city: str) -> None:
    """Add a one-way van route from from_city to to_city."""
    network.setdefault(from_city, [])
    network.setdefault(to_city, [])
    if from_city != to_city and to_city not in network[from_city]:
        network[from_city].append(to_city)


def neighbours(city: str) -> list[str] | None:
    """Return connected cities for city, or print 'City not in network'."""
    if city not in network:
        print("City not in network")
        return None
    return network[city]


def degree(city: str) -> int:
    """Return number of direct routes from city, or -1 if absent."""
    if city not in network:
        print("City not in network")
        return -1
    return len(network[city])


def can_ship_directly(a: str, b: str) -> bool:
    """Return True if a has a direct route to b, else False."""
    return a in network and b in network[a]


def show_network() -> None:
    """Print the full adjacency list."""
    print("Courier Network Adjacency List:")
    for city, connected in network.items():
        print(f"  {city:<12} -> {connected}")


def shortest_hops(start: str, goal: str) -> list[str] | None:
    """Task 1: Return fewest-route path from start to goal using BFS, or None."""
    if start not in network or goal not in network:
        return None
    if start == goal:
        return [start]

    queue: deque[str] = deque([start])
    visited: set[str] = {start}
    parent: dict[str, str | None] = {start: None}

    while queue:
        current = queue.popleft()
        for nb in network[current]:
            if nb not in visited:
                visited.add(nb)
                parent[nb] = current
                if nb == goal:
                    path: list[str] = []
                    node: str | None = goal
                    while node is not None:
                        path.append(node)
                        node = parent[node]
                    path.reverse()
                    return path
                queue.append(nb)

    return None


def reachable_cities(start: str) -> list[str]:
    """Task 2: Return reachable cities in DFS visit order using recursion (no deque)."""
    if start not in network:
        print("City not in network")
        return []

    visited: set[str] = set()
    order: list[str] = []

    def dfs(city: str) -> None:
        visited.add(city)
        order.append(city)
        for nb in network[city]:
            if nb not in visited:
                dfs(nb)

    dfs(start)
    return order


def delivery_zones(start: str) -> None:
    """Task 3: Print cities exactly 1, 2, 3... routes from start using level-order BFS."""
    if start not in network:
        print("City not in network")
        return

    queue: deque[str] = deque([start])
    visited: set[str] = {start}
    zone = 0

    print(f"Delivery zones from {start}:")
    while queue:
        level_size = len(queue)
        zone_cities: list[str] = []
        for _ in range(level_size):
            current = queue.popleft()
            for nb in network[current]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append(nb)
                    zone_cities.append(nb)
        if zone_cities:
            zone += 1
            print(f"  Zone {zone}: {', '.join(zone_cities)}")

    if zone == 0:
        print(f"  No reachable zones from {start} (isolated city)")


def count_regions() -> int:
    """Task 4: Count separate groups of connected cities using a visited set."""
    visited: set[str] = set()
    regions = 0

    for city in network:
        if city not in visited:
            regions += 1
            for member in reachable_cities(city):
                visited.add(member)

    return regions


def init_default_network() -> None:
    """Build 9 main connected Gujarat cities + isolated 'Bhuj' + ('Dahod'<->'Godhra')."""
    network.clear()
    # Region 1: Main 9-city Gujarat network (Porbandar is 3 hops from Ahmedabad)
    add_route("Ahmedabad", "Gandhinagar")
    add_route("Ahmedabad", "Vadodara")
    add_route("Ahmedabad", "Rajkot")
    add_route("Ahmedabad", "Bhavnagar")
    add_route("Vadodara", "Surat")
    add_route("Surat", "Bhavnagar")
    add_route("Rajkot", "Jamnagar")
    add_route("Rajkot", "Junagadh")
    add_route("Bhavnagar", "Junagadh")
    add_route("Junagadh", "Porbandar")

    # Region 2: Isolated city
    add_city("Bhuj")

    # Region 3: Two cities joined only to each other
    add_route("Dahod", "Godhra")


def run_tasks_1_to_4_checks() -> None:
    """Run all Session 24 verification checks for Tasks 1-4."""
    print("=== Task 1: shortest_hops (BFS) ===")
    print("Ahmedabad -> Porbandar (3 hops):", shortest_hops("Ahmedabad", "Porbandar"))
    print("Ahmedabad -> Bhuj (isolated)  :", shortest_hops("Ahmedabad", "Bhuj"))

    print("\n=== Task 2: reachable_cities (Recursive DFS) ===")
    print("From Ahmedabad:", reachable_cities("Ahmedabad"))
    print("From Dahod    :", reachable_cities("Dahod"))

    print("\n=== Task 3: delivery_zones (Level-order BFS) ===")
    delivery_zones("Ahmedabad")
    delivery_zones("Bhuj")

    print("\n=== Task 4: count_regions ===")
    print("Connected regions:", count_regions())


def main() -> None:
    """Task 4: Interactive menu including BFS, DFS, delivery zones, and region count."""
    init_default_network()

    while True:
        print("\n--- Gujarat Courier Network Menu (Session 24) ---")
        print("1. Add route (two-way)")
        print("2. Add one-way route")
        print("3. Show neighbours")
        print("4. Check direct shipping")
        print("5. Show network")
        print("6. Shortest hops (BFS)")
        print("7. Reachable cities (recursive DFS)")
        print("8. Delivery zones (BFS levels)")
        print("9. Count regions")
        print("10. Run Tasks 1-4 checks")
        print("0. Exit")

        choice = input("Choose an option (0-10): ").strip()

        if choice == "0":
            print("Exiting Courier Network.")
            break
        elif choice == "1":
            c1 = input("First city: ").strip()
            c2 = input("Second city: ").strip()
            add_route(c1, c2)
            print(f"Added two-way route: {c1} <-> {c2}")
        elif choice == "2":
            from_c = input("From city: ").strip()
            to_c = input("To city: ").strip()
            add_one_way(from_c, to_c)
            print(f"Added one-way route: {from_c} -> {to_c}")
        elif choice == "3":
            city = input("Enter city name: ").strip()
            nb = neighbours(city)
            if nb is not None:
                print(f"{city} (degree {degree(city)}): {nb}")
        elif choice == "4":
            a = input("Origin city: ").strip()
            b = input("Destination city: ").strip()
            print(f"Direct shipping {a} -> {b}: {can_ship_directly(a, b)}")
        elif choice == "5":
            show_network()
        elif choice == "6":
            start = input("Start city: ").strip()
            goal = input("Goal city: ").strip()
            print(f"Shortest hops {start} -> {goal}: {shortest_hops(start, goal)}")
        elif choice == "7":
            start = input("Start city: ").strip()
            print(f"Reachable from {start}: {reachable_cities(start)}")
        elif choice == "8":
            start = input("Start city: ").strip()
            delivery_zones(start)
        elif choice == "9":
            print(f"Connected regions: {count_regions()}")
        elif choice == "10":
            run_tasks_1_to_4_checks()
        else:
            print("Invalid option. Please choose 0-10.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Sample Run Outputs (Tasks 1-4)
# ==============================================================================
# === Task 1: shortest_hops (BFS) ===
# Ahmedabad -> Porbandar (3 hops): ['Ahmedabad', 'Rajkot', 'Junagadh', 'Porbandar']
# Ahmedabad -> Bhuj (isolated)  : None
#
# === Task 2: reachable_cities (Recursive DFS) ===
# From Ahmedabad: ['Ahmedabad', 'Gandhinagar', 'Vadodara', 'Surat', 'Bhavnagar', 'Junagadh', 'Rajkot', 'Jamnagar', 'Porbandar']
# From Dahod    : ['Dahod', 'Godhra']
#
# === Task 3: delivery_zones (Level-order BFS) ===
# Delivery zones from Ahmedabad:
#   Zone 1: Gandhinagar, Vadodara, Rajkot, Bhavnagar
#   Zone 2: Surat, Jamnagar, Junagadh
#   Zone 3: Porbandar
# Delivery zones from Bhuj:
#   No reachable zones from Bhuj (isolated city)
#
# === Task 4: count_regions ===
# Connected regions: 3

