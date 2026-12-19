"""Mock Judge Harness (Session 28: Mock Coding Session).

Provides run_tests(func, cases) to execute (args_tuple, expected) cases,
report PASS/FAIL per case, print 'Passed X of Y', and measure elapsed time.
"""

import time
from collections.abc import Callable


def run_tests(func: Callable, cases: list[tuple[tuple, object]]) -> tuple[int, int]:
    """Task 1: Run each (args_tuple, expected) case on func and report PASS/FAIL summary."""
    passed = 0
    total = len(cases)
    start = time.perf_counter()

    for idx, (args, expected) in enumerate(cases, start=1):
        actual = func(*args)
        if actual == expected:
            passed += 1
            print(f"Case {idx}: PASS | args={args} -> {actual!r}")
        else:
            print(f"Case {idx}: FAIL | args={args} -> expected {expected!r}, got {actual!r}")

    elapsed = time.perf_counter() - start
    print(f"Passed {passed} of {total} in {elapsed:.6f} seconds\n")
    return passed, total


def add_two(a: int, b: int) -> int:
    """Small sample function for verifying the mock judge."""
    return a + b


if __name__ == "__main__":
    sample_cases = [
        ((2, 3), 5),
        ((10, -4), 6),
        ((7, 8), 99),  # Deliberately wrong expected value to test FAIL reporting
    ]
    print("Testing mock_judge on add_two (1 deliberate FAIL):")
    run_tests(add_two, sample_cases)
