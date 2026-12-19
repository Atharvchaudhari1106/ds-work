"""Course Planner CLI (Session 29: DSA Mini Project).

Menu-driven runner integrating catalog.py and planner.py.
"""

import catalog
import planner


def run_full_demo() -> None:
    """Run all Session 29 Tasks 1-4 verification scenarios."""
    # Reset planner state for clean reproducible demo
    planner.requests.clear()
    planner.approved_courses.clear()
    planner.history.clear()

    # Task 1: Add one new course to catalog
    print("=== Task 1: Add Course CS301 ===")
    catalog.add_course("CS301", "Graph Analytics", 3, ["CS201"])
    print(f"Added CS301: {catalog.courses['CS301']} | prereqs={catalog.prerequisites['CS301']}")

    # Task 2: 3-course chain test (CS101 -> CS102 -> CS201)
    print("\n=== Task 2: 3-Course Chain Prerequisite Tests (CS201) ===")
    print("All prereqs of CS201             :", planner.all_prerequisites("CS201"))
    print("Nothing completed ([])           :", planner.can_enrol("CS201", []))
    print("Only middle completed (['CS102']):", planner.can_enrol("CS201", ["CS102"]))
    print("All completed (['CS101','CS102']):", planner.can_enrol("CS201", ["CS101", "CS102"]))

    # Task 3: 6 requests from 3 fictional students (2 rejected)
    print("\n=== Task 3: Process 6 Requests from 3 Students (2 Rejected) ===")
    demo_requests = [
        ("Aarav", "CS101"),   # Approved
        ("Aarav", "CS102"),   # Approved (has CS101)
        ("Bhavna", "CS201"),  # Rejected (missing CS102, CS101)
        ("Bhavna", "MA101"),  # Approved
        ("Chirag", "DS201"),  # Rejected (missing CS102, CS101, MA101, DS101)
        ("Chirag", "CS101"),  # Approved
    ]
    for student, code in demo_requests:
        planner.add_request(student, code)

    while planner.requests:
        planner.process_next_request()

    # Task 4: Undo last approval and show students' courses
    print("\n=== Task 4: Undo Last Approval & Student Lists ===")
    planner.show_student_courses("Chirag")
    planner.undo_last_approval()
    planner.show_student_courses("Aarav")
    planner.show_student_courses("Bhavna")
    planner.show_student_courses("Chirag")


def main() -> None:
    """Task 4: Interactive menu for course planner operations."""
    while True:
        print("\n--- Course Planner Menu (Session 29) ---")
        print("1. Add enrolment request")
        print("2. Process next request")
        print("3. Undo last approval")
        print("4. Show a student's courses")
        print("5. Run full demo (Tasks 1-4)")
        print("0. Exit")

        choice = input("Choose an option (0-5): ").strip()

        if choice == "0":
            print("Exiting Course Planner.")
            break
        elif choice == "1":
            student = input("Student name: ").strip()
            code = input("Course code (e.g., CS101): ").strip().upper()
            planner.add_request(student, code)
        elif choice == "2":
            planner.process_next_request()
        elif choice == "3":
            planner.undo_last_approval()
        elif choice == "4":
            student = input("Student name: ").strip()
            planner.show_student_courses(student)
        elif choice == "5":
            run_full_demo()
        else:
            print("Invalid option. Please choose 0-5.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Full Demo Output (Tasks 1-4)
# ==============================================================================
# === Task 1: Add Course CS301 ===
# Added CS301: {'title': 'Graph Analytics', 'credits': 3} | prereqs=['CS201']
#
# === Task 2: 3-Course Chain Prerequisite Tests (CS201) ===
# All prereqs of CS201             : ['CS102', 'CS101']
# Nothing completed ([])           : ['CS102', 'CS101']
# Only middle completed (['CS102']): ['CS101']
# All completed (['CS101','CS102']): True
#
# === Task 3: Process 6 Requests from 3 Students (2 Rejected) ===
# Queued request: (Aarav, CS101)
# Queued request: (Aarav, CS102)
# Queued request: (Bhavna, CS201)
# Queued request: (Bhavna, MA101)
# Queued request: (Chirag, DS201)
# Queued request: (Chirag, CS101)
# Approved: Aarav enrolled in CS101
# Approved: Aarav enrolled in CS102
# Rejected (Bhavna, CS201): missing prerequisites ['CS102', 'CS101']
# Approved: Bhavna enrolled in MA101
# Rejected (Chirag, DS201): missing prerequisites ['CS102', 'CS101', 'MA101', 'DS101']
# Approved: Chirag enrolled in CS101
#
# === Task 4: Undo Last Approval & Student Lists ===
# Chirag's approved courses: ['CS101']
# Undid approval: removed CS101 from Chirag
# Aarav's approved courses: ['CS101', 'CS102']
# Bhavna's approved courses: ['MA101']
# Chirag's approved courses: []

