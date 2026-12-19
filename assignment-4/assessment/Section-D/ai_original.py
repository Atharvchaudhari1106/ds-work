"""Section D — Step 1: AI's Original Code (Before Manual Debugging) (M1-A1).

Contains the unedited initial AI-generated solution for computing average
delivery time and longest consecutive on-time streak.
"""


def analyze_deliveries(durations, threshold=30):
    if not durations:
        print("No deliveries recorded.")
        return

    avg_time = sum(durations) / len(durations)

    curr_len = 0
    curr_start = 0
    best_len = 0
    best_start = 0
    best_end = 0

    for i, time in enumerate(durations):
        if time <= threshold:
            if curr_len == 0:
                curr_start = i
            curr_len += 1
        else:
            if curr_len > best_len:
                best_len = curr_len
                best_start = curr_start
                best_end = i - 1
            curr_len = 0

    print(f"Average delivery time: {avg_time:.2f} mins")
    print(f"Longest on-time streak: {best_len}")
    print(f"Streak indices: {best_start} to {best_end}")


if __name__ == "__main__":
    print("=== Test 1: Trailing streak at end of list ===")
    analyze_deliveries([42, 20, 22, 18, 25], threshold=30)

    print("\n=== Test 2: Zero on-time deliveries ===")
    analyze_deliveries([45, 50, 38], threshold=30)

    print("\n=== Test 3: Empty list ===")
    analyze_deliveries([], threshold=30)
