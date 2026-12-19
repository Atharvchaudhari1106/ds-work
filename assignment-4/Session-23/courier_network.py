"""Gujarat Courier Network (Session 23: Graph Representation).

Represents parcel routes as a dictionary adjacency list with:
1. add_route(city1, city2) — undirected route (no duplicates)
2. neighbours(city), degree(city), and busiest-city loop
3. add_one_way(from_city, to_city) and can_ship_directly(a, b)
4. Interactive menu covering all route operations
"""

network: dict[str, list[str]] = {}


def add_route(city1: str, city2: str) -> None:
    """Task 1: Add a bidirectional parcel route between city1 and city2 without duplicates."""
    network.setdefault(city1, [])
    network.setdefault(city2, [])
    if city1 != city2:
        if city2 not in network[city1]:
            network[city1].append(city2)
        if city1 not in network[city2]:
            network[city2].append(city1)


def add_one_way(from_city: str, to_city: str) -> None:
    """Task 3: Add a one-way van route from from_city to to_city."""
    network.setdefault(from_city, [])
    network.setdefault(to_city, [])
    if from_city != to_city and to_city not in network[from_city]:
        network[from_city].append(to_city)


def neighbours(city: str) -> list[str] | None:
    """Task 2: Return connected cities for city, or print 'City not in network'."""
    if city not in network:
        print("City not in network")
        return None
    return network[city]


def degree(city: str) -> int:
    """Task 2: Return number of direct routes from city, or -1 if absent."""
    if city not in network:
        print("City not in network")
        return -1
    return len(network[city])


def most_direct_routes() -> tuple[str, int]:
    """Task 2: Find the city with the most direct routes by looping over network."""
    top_city = ""
    top_count = -1
    for city, connected in network.items():
        if len(connected) > top_count:
            top_city = city
            top_count = len(connected)
    return top_city, top_count


def can_ship_directly(a: str, b: str) -> bool:
    """Task 3: Return True if a has a direct route to b, else False."""
    return a in network and b in network[a]


def show_network() -> None:
    """Print the full adjacency list and the busiest hub city."""
    print("Courier Network Adjacency List:")
    for city, connected in network.items():
        print(f"  {city:<12} -> {connected}")
    top_city, top_count = most_direct_routes()
    print(f"Most direct routes: {top_city} ({top_count} routes)")


def init_default_network() -> None:
    """Task 1: Build the default 9-city Gujarat network using 10 add_route calls."""
    network.clear()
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


def run_tasks_1_to_3_checks() -> None:
    """Run all Session 23 verification checks from Tasks 1, 2, and 3."""
    print("=== Task 1: Default Gujarat Network ===")
    show_network()

    print("\n=== Task 2: Neighbours & Degree Checks ===")
    for city in ("Ahmedabad", "Porbandar", "Pune"):
        nb = neighbours(city)
        deg = degree(city) if nb is not None else -1
        if nb is not None:
            print(f"{city}: neighbours={nb}, degree={deg}")

    print("\n=== Task 3: One-Way Route & Direct Shipping Checks ===")
    add_one_way("Mehsana", "Palanpur")
    print("Added one-way route: Mehsana -> Palanpur")
    print("can_ship_directly('Mehsana', 'Palanpur')     :", can_ship_directly("Mehsana", "Palanpur"))
    print("can_ship_directly('Palanpur', 'Mehsana')     :", can_ship_directly("Palanpur", "Mehsana"))
    print("can_ship_directly('Ahmedabad', 'Gandhinagar'):", can_ship_directly("Ahmedabad", "Gandhinagar"))


def main() -> None:
    """Task 4: Interactive menu for courier graph operations."""
    init_default_network()

    while True:
        print("\n--- Gujarat Courier Network Menu (Session 23) ---")
        print("1. Add route (two-way)")
        print("2. Add one-way route")
        print("3. Show neighbours")
        print("4. Check direct shipping")
        print("5. Show network")
        print("6. Run Tasks 1-3 checks")
        print("0. Exit")

        choice = input("Choose an option (0-6): ").strip()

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
            run_tasks_1_to_3_checks()
        else:
            print("Invalid option. Please choose 0-6.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Session Outputs (Tasks 1-4)
# ==============================================================================
# === Task 1 & 2: Default 9-City Gujarat Network & Degree Checks ===
# Most direct routes: Ahmedabad (4 routes)
# Ahmedabad: neighbours=['Gandhinagar', 'Vadodara', 'Rajkot', 'Bhavnagar'], degree=4
# Porbandar: neighbours=['Junagadh'], degree=1
# Pune     : City not in network
#
# === Task 3: One-Way Route & Direct Shipping ===
# Added one-way route: Mehsana -> Palanpur
# can_ship_directly('Mehsana', 'Palanpur')     : True
# can_ship_directly('Palanpur', 'Mehsana')     : False
# can_ship_directly('Ahmedabad', 'Gandhinagar'): True
#
# === Task 4 Menu Run (Options 1-5) ===
# Option 1: Added two-way route: Vadodara <-> Bharuch
# Option 2: Added one-way route: Anand -> Nadiad
# Option 3: Ahmedabad (degree 4): ['Gandhinagar', 'Vadodara', 'Rajkot', 'Bhavnagar']
# Option 4: Direct shipping Nadiad -> Anand: False
# Option 5: Courier Network Adjacency List:
#   Ahmedabad    -> ['Gandhinagar', 'Vadodara', 'Rajkot', 'Bhavnagar']
#   Gandhinagar  -> ['Ahmedabad']
#   Vadodara     -> ['Ahmedabad', 'Surat', 'Bharuch']
#   Rajkot       -> ['Ahmedabad', 'Jamnagar', 'Junagadh']
#   Bhavnagar    -> ['Ahmedabad', 'Surat', 'Junagadh']
#   Surat        -> ['Vadodara', 'Bhavnagar']
#   Jamnagar     -> ['Rajkot']
#   Junagadh     -> ['Rajkot', 'Bhavnagar', 'Porbandar']
#   Porbandar    -> ['Junagadh']
#   Mehsana      -> ['Palanpur']
#   Palanpur     -> []
#   Bharuch      -> ['Vadodara']
#   Anand        -> ['Nadiad']
#   Nadiad       -> []
# Most direct routes: Ahmedabad (4 routes)

