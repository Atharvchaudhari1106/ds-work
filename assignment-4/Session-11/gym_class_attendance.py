"""Gym Class Attendance & Membership Optimization (Session 11).

Demonstrates Python set operations (&, |, -), deduplication with set(),
safe updates with add()/discard(), and O(n) list vs. O(1) set membership timing.
"""

import time


def is_member_slow(member_id: str, members_list: list[str]) -> bool:
    """Task 4: Check membership against a list (O(n) linear scan)."""
    return member_id in members_list


def is_member_fast(member_id: str, members_set: set[str]) -> bool:
    """Task 4: Check membership against a set (O(1) average hash lookup)."""
    return member_id in members_set


def main() -> None:
    """Run all Session 11 set operations and membership benchmarks."""
    # --- Task 1: Three class sets (>= 8 IDs each) using & and | ---
    yoga = {"GM101", "GM102", "GM103", "GM104", "GM105", "GM106", "GM107", "GM108", "GM109"}
    zumba = {"GM102", "GM103", "GM105", "GM110", "GM111", "GM112", "GM113", "GM114", "GM115"}
    weights = {"GM103", "GM105", "GM106", "GM111", "GM112", "GM116", "GM117", "GM118", "GM119"}

    both_yoga_and_zumba = yoga & zumba
    any_class = yoga | zumba | weights

    print("Task 1 — Class Attendance Sets")
    print("Both Yoga and Zumba (&):", sorted(both_yoga_and_zumba))
    print("Attended any class  (|):", sorted(any_class))

    # --- Task 2: 20 registered IDs using -, &, and | only (no loops or if) ---
    all_members = {
        "GM101", "GM102", "GM103", "GM104", "GM105",
        "GM106", "GM107", "GM108", "GM109", "GM110",
        "GM111", "GM112", "GM113", "GM114", "GM115",
        "GM116", "GM117", "GM118", "GM119", "GM120",
    }

    only_yoga = yoga - (zumba | weights)
    all_three = yoga & zumba & weights
    no_class = all_members - (yoga | zumba | weights)

    print("\nTask 2 — Registered Members Breakdown (set ops only)")
    print("Only Yoga         :", sorted(only_yoga))
    print("All three classes :", sorted(all_three))
    print("No class at all   :", sorted(no_class))

    # --- Task 3: 30-entry sign-in sheet, set(), add(), and discard() ---
    sign_in_sheet = [
        "GM101", "GM102", "GM103", "GM104", "GM105",
        "GM101", "GM106", "GM107", "GM102", "GM108",
        "GM109", "GM110", "GM103", "GM111", "GM112",
        "GM104", "GM113", "GM114", "GM105", "GM115",
        "GM106", "GM107", "GM108", "GM109", "GM110",
        "GM111", "GM112", "GM113", "GM114", "GM115",
    ]
    unique_sign_ins = set(sign_in_sheet)

    print("\nTask 3 — Sign-in Sheet Deduplication")
    print("Raw sign-in count   :", len(sign_in_sheet))
    print("Unique sign-in count:", len(unique_sign_ins))

    unique_sign_ins.add("GM116")
    unique_sign_ins.add("GM117")
    unique_sign_ins.discard("GM999")  # Safe when ID is absent (no remove())

    print("After 2 late adds & discard('GM999'), unique count:", len(unique_sign_ins))
    print("Updated attendees:", sorted(unique_sign_ins))

    # --- Task 4: 20,000 members & 2,000 lookups (is_member_slow vs is_member_fast) ---
    member_list = [f"GM{i:05d}" for i in range(1, 20001)]
    member_set = set(member_list)
    lookup_ids = (
        [f"GM{i * 20:05d}" for i in range(1, 1001)]
        + [f"GM{i:05d}" for i in range(50001, 51001)]
    )

    start_slow = time.perf_counter()
    slow_hits = 0
    for mid in lookup_ids:
        if is_member_slow(mid, member_list):
            slow_hits += 1
    slow_time = time.perf_counter() - start_slow

    start_fast = time.perf_counter()
    fast_hits = 0
    for mid in lookup_ids:
        if is_member_fast(mid, member_set):
            fast_hits += 1
    fast_time = time.perf_counter() - start_fast

    print(f"\nTask 4 — Membership Benchmark (2,000 lookups on 20,000 IDs, {slow_hits}/{fast_hits} hits)")
    print(f"is_member_slow (list): {slow_time:.6f} seconds")
    print(f"is_member_fast (set) : {fast_time:.6f} seconds")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Output (python gym_class_attendance.py)
# ==============================================================================
# Task 1 — Class Attendance Sets
# Both Yoga and Zumba (&): ['GM102', 'GM103', 'GM105']
# Attended any class  (|): ['GM101', 'GM102', 'GM103', 'GM104', 'GM105', 'GM106', 'GM107', 'GM108', 'GM109', 'GM110', 'GM111', 'GM112', 'GM113', 'GM114', 'GM115', 'GM116', 'GM117', 'GM118', 'GM119']
#
# Task 2 — Registered Members Breakdown (set ops only)
# Only Yoga         : ['GM101', 'GM104', 'GM107', 'GM108', 'GM109']
# All three classes : ['GM103', 'GM105']
# No class at all   : ['GM120']
#
# Task 3 — Sign-in Sheet Deduplication
# Raw sign-in count   : 30
# Unique sign-in count: 15
# After 2 late adds & discard('GM999'), unique count: 17
# Updated attendees: ['GM101', 'GM102', 'GM103', 'GM104', 'GM105', 'GM106', 'GM107', 'GM108', 'GM109', 'GM110', 'GM111', 'GM112', 'GM113', 'GM114', 'GM115', 'GM116', 'GM117']
#
# Task 4 — Membership Benchmark (2,000 lookups on 20,000 IDs, 1000/1000 hits)
# is_member_slow (list): 0.192848 seconds
# is_member_fast (set) : 0.000256 seconds

