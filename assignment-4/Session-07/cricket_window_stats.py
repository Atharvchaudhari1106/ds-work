"""Cricket Window Stats (Session 7: Sliding Window Technique).

Applies fixed-size and variable-size sliding windows to 20-over cricket data:
1. best_fixed_window(runs, k) — max runs over k consecutive overs
2. shortest_window_for_target(runs, target) — fewest overs reaching target runs
3. longest_different_bowlers(bowlers) — longest streak with no repeated bowler
"""

# 20 overs of runs scored (values between 2 and 18)
RUNS_PER_OVER = [6, 10, 4, 14, 18, 9, 2, 12, 16, 15, 7, 11, 5, 17, 13, 8, 16, 14, 18, 12]

# 20 overs bowled by 6 rotating bowlers with occasional spell changes
BOWLERS_PER_OVER = [
    "Bumrah", "Siraj", "Bumrah", "Siraj", "Shami",
    "Kuldeep", "Jadeja", "Hardik", "Kuldeep", "Jadeja",
    "Shami", "Bumrah", "Hardik", "Kuldeep", "Siraj",
    "Jadeja", "Shami", "Bumrah", "Hardik", "Bumrah",
]


def best_fixed_window(runs: list[int], k: int) -> tuple[int, int]:
    """Task 1: Return (1-based start over, max total) for k consecutive overs."""
    window_sum = 0
    for i in range(k):
        window_sum += runs[i]

    best_total = window_sum
    best_start_over = 1

    for i in range(k, len(runs)):
        window_sum += runs[i] - runs[i - k]
        if window_sum > best_total:
            best_total = window_sum
            best_start_over = i - k + 2

    return best_start_over, best_total


def shortest_window_for_target(runs: list[int], target: int) -> tuple[int, int] | None:
    """Task 2: Return (1-based start over, length) of smallest stretch >= target, or None."""
    left = 0
    window_sum = 0
    best_start_over = None
    best_length = None

    for right, over_runs in enumerate(runs):
        window_sum += over_runs
        while window_sum >= target:
            current_len = right - left + 1
            if best_length is None or current_len < best_length:
                best_length = current_len
                best_start_over = left + 1
            window_sum -= runs[left]
            left += 1

    if best_start_over is None or best_length is None:
        return None
    return best_start_over, best_length


def longest_different_bowlers(bowlers: list[str]) -> int:
    """Task 3: Return longest stretch of consecutive overs with distinct bowlers."""
    seen: set[str] = set()
    left = 0
    best_length = 0

    for right, bowler in enumerate(bowlers):
        while bowler in seen:
            seen.remove(bowlers[left])
            left += 1
        seen.add(bowler)
        current_len = right - left + 1
        if current_len > best_length:
            best_length = current_len

    return best_length


def main() -> None:
    """Task 4: Interactive menu for the three sliding-window analyses."""
    print("20-over runs:", RUNS_PER_OVER)
    print("20-over bowlers:", BOWLERS_PER_OVER)

    while True:
        print("\n--- Cricket Window Stats Menu (Session 7) ---")
        print("1. Best fixed window of k overs")
        print("2. Shortest window to reach target runs")
        print("3. Longest stretch of different bowlers")
        print("0. Exit")

        choice = input("Choose an option (0-3): ").strip()

        if choice == "0":
            print("Exiting Cricket Window Stats.")
            break

        elif choice == "1":
            k = int(input("Enter window size k (1-20): ").strip())
            if k < 1 or k > len(RUNS_PER_OVER):
                print("Invalid k")
                continue
            start_over, total = best_fixed_window(RUNS_PER_OVER, k)
            end_over = start_over + k - 1
            print(f"Best {k}-over window: overs {start_over}..{end_over} with {total} runs")

        elif choice == "2":
            target = int(input("Enter target runs: ").strip())
            result = shortest_window_for_target(RUNS_PER_OVER, target)
            if result is None:
                print(f"Target {target} not reached: None")
            else:
                start_over, length = result
                end_over = start_over + length - 1
                print(f"Shortest window for >= {target} runs: starts at over {start_over} (overs {start_over}..{end_over}, length {length})")

        elif choice == "3":
            raw = input("Enter comma-separated bowlers (or blank for default 20 overs): ").strip()
            bowler_list = [b.strip() for b in raw.split(",") if b.strip()] if raw else BOWLERS_PER_OVER
            streak = longest_different_bowlers(bowler_list)
            print(f"Longest different-bowler stretch ({len(bowler_list)} overs): {streak} overs")

        else:
            print("Invalid option. Please choose 0-3.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# Task 1 — best_fixed_window (20 overs):
# Best 3-over window: overs 17..19 with 48 runs
# Best 5-over window: overs 15..19 with 69 runs
# Best 20-over window: overs 1..20 with 227 runs
# k = 0  -> Invalid k
# k = 25 -> Invalid k
#
# Task 2 — shortest_window_for_target (20 overs):
# Shortest window for >= 50 runs: starts at over 8 (overs 8..11, length 4)
# Shortest window for >= 100 runs: starts at over 12 (overs 12..19, length 8)
# Target 500 not reached: None
#
# Task 3 — longest_different_bowlers:
# Longest different-bowler stretch (20 overs): 6 overs
# Longest different-bowler stretch (5 overs): 1 overs

