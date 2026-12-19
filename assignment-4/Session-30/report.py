"""Interview Prep Complexity Report (Session 30).

Measures worst-case scaling (target=-1, no valid pair) of two_sum_brute
vs. two_sum_dict across 500, 1000, 2000, and 4000 items and prints growth labels.
"""

from complexity_lab import growth_label, measure
from stress_test import two_sum_brute, two_sum_dict


def main() -> None:
    """Task 4: Time both two-sum implementations in worst case and print report table."""
    sizes = [500, 1000, 2000, 4000]
    candidates = [
        ("two_sum_brute", lambda data: two_sum_brute(data, -1)),
        ("two_sum_dict", lambda data: two_sum_dict(data, -1)),
    ]

    print("Worst-Case Two-Sum Growth Report (n = 500, 1000, 2000, 4000; target = -1)")
    print(f"{'Function':<18} | {'Growth Label':<18}")
    print("-" * 39)

    for name, fn in candidates:
        timings = measure(fn, sizes)
        label = growth_label(timings)
        print(f"{name:<18} | {label:<18}")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Report Output (python report.py)
# ==============================================================================
# Worst-Case Two-Sum Growth Report (n = 500, 1000, 2000, 4000; target = -1)
# Function           | Growth Label      
# ---------------------------------------
# two_sum_brute      | O(n squared)      
# two_sum_dict       | O(n)              

