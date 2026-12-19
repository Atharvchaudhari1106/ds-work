"""Two-Sum Stress Test (Session 30: Review + Industry Interview Preparation).

Compares brute-force two_sum_brute(nums, target) against O(n) two_sum_dict(nums, target)
across 200 randomized test cases (lengths 0..8, values 1..10).
"""

import random


def two_sum_brute(nums: list[int], target: int) -> tuple[int, int] | None:
    """Task 3: O(n^2) brute-force two sum using nested loops."""
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return i, j
    return None


def two_sum_dict(nums: list[int], target: int) -> tuple[int, int] | None:
    """Task 3: O(n) two sum using a dictionary of seen values."""
    seen: dict[int, int] = {}
    for idx, val in enumerate(nums):
        needed = target - val
        if needed in seen:
            return seen[needed], idx
        seen[val] = idx
    return None


def run_stress_test(num_cases: int = 200) -> bool:
    """Generate num_cases random lists/targets and verify both implementations agree."""
    random.seed(42)

    for case_num in range(1, num_cases + 1):
        length = random.randint(0, 8)
        nums = [random.randint(1, 10) for _ in range(length)]
        target = random.randint(1, 22)

        res_brute = two_sum_brute(nums, target)
        res_dict = two_sum_dict(nums, target)

        if (res_brute is None) != (res_dict is None):
            print(
                f"FAIL on case {case_num}: nums={nums}, target={target}, "
                f"brute={res_brute}, dict={res_dict}"
            )
            return False

        for label, res in (("brute", res_brute), ("dict", res_dict)):
            if res is not None:
                i, j = res
                if i == j or nums[i] + nums[j] != target:
                    print(
                        f"FAIL ({label}) on case {case_num}: nums={nums}, "
                        f"target={target}, returned={res}"
                    )
                    return False

    print(f"All {num_cases} cases agree")
    return True


if __name__ == "__main__":
    run_stress_test(200)
