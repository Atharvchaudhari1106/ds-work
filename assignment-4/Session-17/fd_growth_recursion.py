"""FD Growth Recursion (Session 17: Recursion Basics).

Implements:
1. fd_value(principal, rate_percent, years, depth=0, trace=True) — recursive compounding
2. Call-stack depth indentation trace on entry and return
3. fd_value_loop(principal, rate_percent, years) — iterative equivalent & 800-year benchmark
4. safe_fd_value(principal, rate_percent, years) — RecursionError fallback to loop
"""

import sys
import time

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def fd_value(
    principal: float,
    rate_percent: float,
    years: int,
    depth: int = 0,
    trace: bool = True,
) -> float:
    """Task 1 & 2: Recursively compute FD value with optional indented call trace."""
    indent = "  " * depth
    if trace:
        print(f"{indent}Enter fd_value(principal={principal}, years={years})")

    if years == 0:
        result = float(principal)
    else:
        prev_value = fd_value(principal, rate_percent, years - 1, depth + 1, trace=trace)
        result = prev_value * (1 + rate_percent / 100)

    if trace:
        print(f"{indent}Return fd_value(principal={principal}, years={years}) -> ₹{result:.2f}")
    return result


def fd_value_loop(principal: float, rate_percent: float, years: int) -> float:
    """Task 3: Compute FD value with yearly compounding using a for loop."""
    value = float(principal)
    multiplier = 1 + rate_percent / 100
    for _ in range(years):
        value *= multiplier
    return value


def safe_fd_value(principal: float, rate_percent: float, years: int) -> float:
    """Task 4: Use recursive fd_value; fall back to loop if RecursionError occurs."""
    try:
        return fd_value(principal, rate_percent, years, trace=False)
    except RecursionError:
        print("Too deep for recursion, using loop")
        return fd_value_loop(principal, rate_percent, years)


def run_builtin_tests() -> None:
    """Run all required Session 17 verification tests (Tasks 1-4)."""
    # Task 1: ₹10000 at 7% for 0, 1, and 5 years
    print("=== Task 1: ₹10000 at 7% for 0, 1, 5 years ===")
    for yrs in (0, 1, 5):
        val = fd_value(10000, 7, yrs, trace=False)
        print(f"  {yrs} year(s): ₹{round(val, 2):.2f}")

    # Task 2: 3-year deposit trace with depth indentation
    print("\n=== Task 2: Recursive Call Trace (₹10000 at 7%, 3 years) ===")
    fd_value(10000, 7, 3, trace=True)

    # Task 3: 5-year match check & 800-year timing comparison
    print("\n=== Task 3: Recursive vs. Loop (5 years check & 800 years benchmark) ===")
    rec_5 = round(fd_value(10000, 7, 5, trace=False), 2)
    loop_5 = round(fd_value_loop(10000, 7, 5), 2)
    print(f"5-year match: recursive=₹{rec_5:.2f}, loop=₹{loop_5:.2f}, equal={rec_5 == loop_5}")

    t0 = time.perf_counter()
    rec_800 = fd_value(10000, 7, 800, trace=False)
    rec_time = time.perf_counter() - t0

    t1 = time.perf_counter()
    loop_800 = fd_value_loop(10000, 7, 800)
    loop_time = time.perf_counter() - t1

    print(f"800 years (recursive): {rec_800:.4e} in {rec_time:.6f} seconds")
    print(f"800 years (loop)     : {loop_800:.4e} in {loop_time:.6f} seconds")

    # Task 4: safe_fd_value with 10 years and 5000 years
    print("\n=== Task 4: safe_fd_value (10 years & 5000 years) ===")
    val_10 = safe_fd_value(10000, 7, 10)
    print(f"10 years  : ₹{val_10:.2f}")
    val_5000 = safe_fd_value(10000, 7, 5000)
    print(f"5000 years: {val_5000:.4e}")


def main() -> None:
    """Task 4: Repeating menu for FD growth calculations and trace/benchmarks."""
    while True:
        print("\n--- FD Growth Recursion Menu (Session 17) ---")
        print("1. Calculate FD value (safe_fd_value)")
        print("2. Show recursive call trace")
        print("3. Run all Tasks 1-4 tests & 800-year benchmark")
        print("0. Exit")

        choice = input("Choose an option (0-3): ").strip()

        if choice == "0":
            print("Exiting FD Growth Calculator.")
            break

        elif choice == "1":
            principal = float(input("Principal (₹): ").strip())
            rate = float(input("Annual rate (%): ").strip())
            years = int(input("Years: ").strip())
            val = safe_fd_value(principal, rate, years)
            if val < 1e12:
                print(f"FD value after {years} year(s): ₹{round(val, 2):.2f}")
            else:
                print(f"FD value after {years} year(s): {val:.4e}")

        elif choice == "2":
            principal = float(input("Principal (₹): ").strip())
            rate = float(input("Annual rate (%): ").strip())
            years = int(input("Years (recommended <= 10): ").strip())
            fd_value(principal, rate, years, trace=True)

        elif choice == "3":
            run_builtin_tests()

        else:
            print("Invalid option. Please choose 0-3.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# === Task 1: ₹10000 at 7% for 0, 1, 5 years ===
#   0 year(s): ₹10000.00
#   1 year(s): ₹10700.00
#   5 year(s): ₹14025.52
#
# === Task 2: Recursive Call Trace (₹10000 at 7%, 3 years) ===
# Enter fd_value(principal=10000, years=3)
#   Enter fd_value(principal=10000, years=2)
#     Enter fd_value(principal=10000, years=1)
#       Enter fd_value(principal=10000, years=0)
#       Return fd_value(principal=10000, years=0) -> ₹10000.00
#     Return fd_value(principal=10000, years=1) -> ₹10700.00
#   Return fd_value(principal=10000, years=2) -> ₹11449.00
# Return fd_value(principal=10000, years=3) -> ₹12250.43
#
# === Task 3: Recursive vs. Loop (5 years check & 800 years benchmark) ===
# 5-year match: recursive=₹14025.52, loop=₹14025.52, equal=True
# 800 years (recursive): 3.2138e+27 in 0.000561 seconds
# 800 years (loop)     : 3.2138e+27 in 0.000011 seconds
#
# === Task 4: safe_fd_value (10 years & 5000 years) ===
# 10 years  : ₹19671.51
# Too deep for recursion, using loop
# 5000 years: 8.2964e+150

