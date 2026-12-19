"""Section D — Step 2: Corrected & Tested Solution (M1-A1).

Fixes three issues found during manual testing of the AI's original code:
1. Trailing-streak bug: updating best streak inside the on-time branch ensures
   a streak ending on the final element is never dropped.
2. Zero-streak misleading indices: uses None when no delivery is on-time instead
   of printing fake indices 0 to 0.
3. Strict threshold & validation: checks `duration < threshold` ("under") and
   rejects negative delivery durations.
"""


def analyze_deliveries(
    durations: list[float],
    threshold: float = 30.0,
) -> tuple[float | None, int, int | None, int | None]:
    """Compute average duration and longest streak strictly under `threshold`."""
    if not durations:
        print("No deliveries recorded (empty list).")
        return (None, 0, None, None)

    for duration in durations:
        if duration < 0:
            raise ValueError(f"Delivery duration cannot be negative: {duration}")

    avg_time = sum(durations) / len(durations)

    curr_len = 0
    curr_start = 0
    best_len = 0
    best_start: int | None = None
    best_end: int | None = None

    for idx, duration in enumerate(durations):
        if duration < threshold:
            if curr_len == 0:
                curr_start = idx
            curr_len += 1
            if curr_len > best_len:
                best_len = curr_len
                best_start = curr_start
                best_end = idx
        else:
            curr_len = 0

    print(f"Average delivery time: {avg_time:.2f} mins")
    print(f"Longest on-time streak (< {threshold} mins): {best_len}")
    if best_start is not None and best_end is not None:
        print(f"Streak indices: {best_start} to {best_end}")
    else:
        print("Streak indices: None (no deliveries under threshold)")

    return (avg_time, best_len, best_start, best_end)


def run_tests() -> None:
    """Verify edge cases caught during manual testing."""
    # Empty list
    assert analyze_deliveries([], threshold=30) == (None, 0, None, None)

    # Trailing streak at the end of the list
    avg1, len1, s1, e1 = analyze_deliveries([42, 20, 22, 18, 25], threshold=30)
    assert len1 == 4 and s1 == 1 and e1 == 4
    assert avg1 is not None and abs(avg1 - 25.4) < 1e-9

    # Zero on-time deliveries
    avg2, len2, s2, e2 = analyze_deliveries([45, 50, 38], threshold=30)
    assert len2 == 0 and s2 is None and e2 is None
    assert avg2 is not None and abs(avg2 - 44.333333333333336) < 1e-9

    # Exact threshold value (30) should NOT count as "under 30"
    _, len3, s3, e3 = analyze_deliveries([20, 30, 25, 28], threshold=30)
    assert len3 == 2 and s3 == 2 and e3 == 3

    print("\nAll Section D tests passed!")


if __name__ == "__main__":
    print("=== Section D — Corrected Delivery Streak Analyzer ===\n")
    weekly_deliveries = [24, 19, 32, 28, 25, 22, 29, 35, 27, 21]
    analyze_deliveries(weekly_deliveries, threshold=30)
    print("\n--- Edge-Case Verification ---")
    run_tests()
