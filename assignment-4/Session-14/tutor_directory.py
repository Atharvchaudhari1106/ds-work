"""Tutor Directory (Session 14: Insertion Sort & Built-in Sort).

Implements:
1. insertion_sort_by_experience(tutors) — manual insertion sort (shifting right)
2. sort_by_fee_desc(tutors) & sort_by_name(tutors) — sorted() without mutating original
3. sort_subject_then_fee(tutors) — multi-key tuple sorting (subject A-Z, fee asc)
4. Menu including an in-place list.sort(key=...) option
"""

import sys

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

tutors: list[dict] = [
    {"name": "Rohan Mehta", "subject": "Physics", "experience_years": 6, "fee": 700},
    {"name": "Ananya Joshi", "subject": "Mathematics", "experience_years": 2, "fee": 450},
    {"name": "Vikram Desai", "subject": "Python", "experience_years": 8, "fee": 900},
    {"name": "Priya Nair", "subject": "Mathematics", "experience_years": 4, "fee": 600},
    {"name": "Kabir Shah", "subject": "Chemistry", "experience_years": 1, "fee": 400},
    {"name": "Meera Patel", "subject": "Physics", "experience_years": 5, "fee": 550},
    {"name": "Dev Kulkarni", "subject": "Python", "experience_years": 3, "fee": 650},
    {"name": "Neha Verma", "subject": "Mathematics", "experience_years": 7, "fee": 500},
]


def print_tutor_table(title: str, tutor_list: list[dict]) -> None:
    """Print a formatted table of tutors."""
    print(f"\n{title}")
    print(f"{'Name':<16} | {'Subject':<13} | {'Exp (yrs)':>9} | {'Fee (₹/hr)':>10}")
    print("-" * 57)
    for t in tutor_list:
        print(
            f"{t['name']:<16} | {t['subject']:<13} | "
            f"{t['experience_years']:>9} | {t['fee']:>10}"
        )


def insertion_sort_by_experience(tutor_list: list[dict]) -> list[dict]:
    """Task 1: Sort a copy least-experience-first by shifting larger items right."""
    arr = list(tutor_list)
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j]["experience_years"] > current["experience_years"]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current
    return arr


def sort_by_fee_desc(tutor_list: list[dict]) -> list[dict]:
    """Task 2: Return tutors sorted by fee highest first using sorted()."""
    return sorted(tutor_list, key=lambda t: t["fee"], reverse=True)


def sort_by_name(tutor_list: list[dict]) -> list[dict]:
    """Task 2: Return tutors sorted by name A to Z using sorted()."""
    return sorted(tutor_list, key=lambda t: t["name"].lower())


def sort_subject_then_fee(tutor_list: list[dict]) -> list[dict]:
    """Task 3: Group by subject A-Z, then cheapest fee first via tuple key."""
    return sorted(tutor_list, key=lambda t: (t["subject"].lower(), t["fee"]))


def main() -> None:
    """Task 4: Interactive menu for non-mutating sorts and in-place list.sort()."""
    while True:
        print("\n--- Tutor Directory Menu (Session 14) ---")
        print("1. Insertion sort by experience (least first)")
        print("2. Sort by fee (highest first)")
        print("3. Sort by name (A to Z)")
        print("4. Sort by subject (A to Z) then fee (cheapest first)")
        print("5. Sort original list in place by name using list.sort()")
        print("0. Exit")

        choice = input("Choose an option (0-5): ").strip()

        if choice == "0":
            print("Exiting Tutor Directory.")
            break

        elif choice == "1":
            result = insertion_sort_by_experience(tutors)
            print_tutor_table("Tutors Sorted by Experience (Insertion Sort)", result)

        elif choice == "2":
            result = sort_by_fee_desc(tutors)
            print_tutor_table("Tutors Sorted by Fee (Highest First)", result)
            print_tutor_table("Original 'tutors' List (Unchanged)", tutors)

        elif choice == "3":
            result = sort_by_name(tutors)
            print_tutor_table("Tutors Sorted by Name (A to Z)", result)
            print_tutor_table("Original 'tutors' List (Unchanged)", tutors)

        elif choice == "4":
            result = sort_subject_then_fee(tutors)
            print_tutor_table("Tutors Sorted by Subject (A-Z) Then Fee (Lowest First)", result)

        elif choice == "5":
            tutors.sort(key=lambda t: t["name"].lower())
            print_tutor_table("Original 'tutors' List After In-Place list.sort() by Name", tutors)

        else:
            print("Invalid option. Please choose 0-5.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4: Options 1 through 5)
# ==============================================================================
# Option 1 — Tutors Sorted by Experience (Insertion Sort):
# Name             | Subject       | Exp (yrs) | Fee (₹/hr)
# ---------------------------------------------------------
# Kabir Shah       | Chemistry     |         1 |        400
# Ananya Joshi     | Mathematics   |         2 |        450
# Dev Kulkarni     | Python        |         3 |        650
# Priya Nair       | Mathematics   |         4 |        600
# Meera Patel      | Physics       |         5 |        550
# Rohan Mehta      | Physics       |         6 |        700
# Neha Verma       | Mathematics   |         7 |        500
# Vikram Desai     | Python        |         8 |        900
#
# Option 2 — Tutors Sorted by Fee (Highest First) [original 'tutors' unchanged]:
# Name             | Subject       | Exp (yrs) | Fee (₹/hr)
# ---------------------------------------------------------
# Vikram Desai     | Python        |         8 |        900
# Rohan Mehta      | Physics       |         6 |        700
# Dev Kulkarni     | Python        |         3 |        650
# Priya Nair       | Mathematics   |         4 |        600
# Meera Patel      | Physics       |         5 |        550
# Neha Verma       | Mathematics   |         7 |        500
# Ananya Joshi     | Mathematics   |         2 |        450
# Kabir Shah       | Chemistry     |         1 |        400
#
# Option 3 — Tutors Sorted by Name (A to Z) [original 'tutors' unchanged]:
# Name             | Subject       | Exp (yrs) | Fee (₹/hr)
# ---------------------------------------------------------
# Ananya Joshi     | Mathematics   |         2 |        450
# Dev Kulkarni     | Python        |         3 |        650
# Kabir Shah       | Chemistry     |         1 |        400
# Meera Patel      | Physics       |         5 |        550
# Neha Verma       | Mathematics   |         7 |        500
# Priya Nair       | Mathematics   |         4 |        600
# Rohan Mehta      | Physics       |         6 |        700
# Vikram Desai     | Python        |         8 |        900
#
# Option 4 — Tutors Sorted by Subject (A-Z) Then Fee (Lowest First):
# Name             | Subject       | Exp (yrs) | Fee (₹/hr)
# ---------------------------------------------------------
# Kabir Shah       | Chemistry     |         1 |        400
# Ananya Joshi     | Mathematics   |         2 |        450
# Neha Verma       | Mathematics   |         7 |        500
# Priya Nair       | Mathematics   |         4 |        600
# Meera Patel      | Physics       |         5 |        550
# Rohan Mehta      | Physics       |         6 |        700
# Dev Kulkarni     | Python        |         3 |        650
# Vikram Desai     | Python        |         8 |        900
#
# Option 5 — Original 'tutors' List After In-Place list.sort() by Name:
# Name             | Subject       | Exp (yrs) | Fee (₹/hr)
# ---------------------------------------------------------
# Ananya Joshi     | Mathematics   |         2 |        450
# Dev Kulkarni     | Python        |         3 |        650
# Kabir Shah       | Chemistry     |         1 |        400
# Meera Patel      | Physics       |         5 |        550
# Neha Verma       | Mathematics   |         7 |        500
# Priya Nair       | Mathematics   |         4 |        600
# Rohan Mehta      | Physics       |         6 |        700
# Vikram Desai     | Python        |         8 |        900

