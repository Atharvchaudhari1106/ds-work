"""Run All Cinema Mock Round Solutions (Session 28: Mock Coding Session).

Executes missing_seat, compress_row, and first_repeated_booking through run_tests().
"""

from mock_judge import run_tests
from solutions import compress_row, first_repeated_booking, missing_seat


def main() -> None:
    """Run all three mock-round problems with at least 4 test cases each."""
    missing_seat_cases = [
        (([1], 2), 2),
        (([2], 2), 1),
        (([3, 1, 5, 2], 5), 4),
        (([8, 2, 7, 1, 6, 4, 3], 8), 5),
        (([2, 3, 4, 5, 6], 6), 1),
    ]

    compress_row_cases = [
        (("AAABBC",), "A3B2C1"),
        (("",), ""),
        (("X",), "X1"),
        (("AABBAA",), "A2B2A2"),
        (("CCCCCD",), "C5D1"),
    ]

    repeated_booking_cases = [
        ((["B101", "B102", "B103", "B102", "B101"],), "B102"),
        ((["B201", "B202", "B203"],), None),
        (([],), None),
        ((["BK9", "BK9"],), "BK9"),
        ((["A1", "B2", "C3", "C3", "A1"],), "C3"),
    ]

    print("=== Problem 1: missing_seat(sold, n) ===")
    run_tests(missing_seat, missing_seat_cases)

    print("=== Problem 2: compress_row(row) ===")
    run_tests(compress_row, compress_row_cases)

    print("=== Problem 3: first_repeated_booking(ids) ===")
    run_tests(first_repeated_booking, repeated_booking_cases)


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Output (python run_all.py)
# ==============================================================================
# === Problem 1: missing_seat(sold, n) ===
# Case 1: PASS | args=([1], 2) -> 2
# Case 2: PASS | args=([2], 2) -> 1
# Case 3: PASS | args=([3, 1, 5, 2], 5) -> 4
# Case 4: PASS | args=([8, 2, 7, 1, 6, 4, 3], 8) -> 5
# Case 5: PASS | args=([2, 3, 4, 5, 6], 6) -> 1
# Passed 5 of 5 in 0.000014 seconds
#
# === Problem 2: compress_row(row) ===
# Case 1: PASS | args=('AAABBC',) -> 'A3B2C1'
# Case 2: PASS | args=('',) -> ''
# Case 3: PASS | args=('X',) -> 'X1'
# Case 4: PASS | args=('AABBAA',) -> 'A2B2A2'
# Case 5: PASS | args=('CCCCCD',) -> 'C5D1'
# Passed 5 of 5 in 0.000012 seconds
#
# === Problem 3: first_repeated_booking(ids) ===
# Case 1: PASS | args=(['B101', 'B102', 'B103', 'B102', 'B101'],) -> 'B102'
# Case 2: PASS | args=(['B201', 'B202', 'B203'],) -> None
# Case 3: PASS | args=([],) -> None
# Case 4: PASS | args=(['BK9', 'BK9'],) -> 'BK9'
# Case 5: PASS | args=(['A1', 'B2', 'C3', 'C3', 'A1'],) -> 'C3'
# Passed 5 of 5 in 0.000010 seconds

