"""Section B — Task 4: Delivery Partner Ranking & Route Check (Python • DSA • M1-A1).

Stores delivery partners as a list of dictionaries, ranks them using `sorted()`
with a custom key, prints the top 3 partners, and recursively verifies whether
a path exists between two delivery zones in an adjacency-list graph.
"""

DELIVERY_PARTNERS: list[dict[str, object]] = [
    {"name": "Rohan Verma", "rating": 4.7, "deliveries_completed": 310},
    {"name": "Sneha Patel", "rating": 4.9, "deliveries_completed": 420},
    {"name": "Vikram Rao", "rating": 4.5, "deliveries_completed": 195},
    {"name": "Ananya Iyer", "rating": 4.9, "deliveries_completed": 510},
    {"name": "Karan Mehta", "rating": 4.8, "deliveries_completed": 275},
    {"name": "Pooja Nair", "rating": 4.6, "deliveries_completed": 340},
]

DELIVERY_ZONE_GRAPH: dict[str, list[str]] = {
    "Zone-A": ["Zone-B", "Zone-C"],
    "Zone-B": ["Zone-A", "Zone-D"],
    "Zone-C": ["Zone-A", "Zone-E"],
    "Zone-D": ["Zone-B", "Zone-E", "Zone-F"],
    "Zone-E": ["Zone-C", "Zone-D"],
    "Zone-F": ["Zone-D"],
    "Zone-G": ["Zone-H"],  # Disconnected island for negative route test
    "Zone-H": ["Zone-G"],
}


def rank_partners(partners: list[dict[str, object]]) -> list[dict[str, object]]:
    """Sort partners descending by rating, breaking ties by deliveries_completed."""
    return sorted(
        partners,
        key=lambda p: (float(p["rating"]), int(p["deliveries_completed"])),
        reverse=True,
    )


def has_route_recursive(
    graph: dict[str, list[str]],
    current_zone: str,
    target_zone: str,
    visited: set[str] | None = None,
) -> bool:
    """Recursively check via DFS whether a path exists from current_zone to target_zone."""
    if current_zone not in graph or target_zone not in graph:
        return False
    if current_zone == target_zone:
        return True

    if visited is None:
        visited = set()

    visited.add(current_zone)

    for neighbor in graph[current_zone]:
        if neighbor not in visited:
            if has_route_recursive(graph, neighbor, target_zone, visited):
                return True

    return False


def main() -> None:
    """Print ranked delivery partners (top 3) and recursive route checks."""
    print("=== Section B — Task 4: Delivery Partner Ranking & Route Check ===\n")

    ranked = rank_partners(DELIVERY_PARTNERS)
    print("All Partners Sorted by Rating (Custom Key):")
    for idx, partner in enumerate(ranked, start=1):
        print(
            f"  {idx}. {partner['name']:<14} | Rating: {partner['rating']:.1f} "
            f"| Deliveries: {partner['deliveries_completed']}"
        )

    print("\nTop 3 Ranked Delivery Partners:")
    for idx, partner in enumerate(ranked[:3], start=1):
        print(
            f"  #{idx} {partner['name']} — Rating {partner['rating']:.1f} "
            f"({partner['deliveries_completed']} deliveries)"
        )

    print("\nRecursive Delivery Route Checks:")
    route_queries = [
        ("Zone-A", "Zone-F"),
        ("Zone-C", "Zone-B"),
        ("Zone-A", "Zone-H"),
    ]
    for start_zone, end_zone in route_queries:
        reachable = has_route_recursive(DELIVERY_ZONE_GRAPH, start_zone, end_zone)
        status = "Path EXISTS" if reachable else "NO path exists"
        print(f"  {start_zone} -> {end_zone}: {status}")


if __name__ == "__main__":
    main()
