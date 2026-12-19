"""Course Enrolment Planner (Session 29: DSA Mini Project).

Combines:
1. Recursive DFS (all_prerequisites & can_enrol)
2. FIFO deque of enrolment requests (process_next_request)
3. LIFO stack history of approved enrolments (undo_last_approval)
"""

from collections import deque

import catalog

requests: deque[tuple[str, str]] = deque()
approved_courses: dict[str, list[str]] = {}
history: list[tuple[str, str]] = []


def all_prerequisites(code: str) -> list[str]:
    """Task 2: Return every direct and indirect prerequisite using recursive DFS."""
    visited: set[str] = set()
    result: list[str] = []

    def dfs(course_code: str) -> None:
        for prereq in catalog.prerequisites.get(course_code, []):
            if prereq not in visited:
                visited.add(prereq)
                result.append(prereq)
                dfs(prereq)

    dfs(code)
    return result


def can_enrol(code: str, completed: list[str]) -> bool | list[str]:
    """Task 2: Return True if all direct/indirect prereqs are completed, else missing list."""
    if code not in catalog.courses:
        return [f"Unknown course: {code}"]
    completed_set = set(completed)
    missing = [req for req in all_prerequisites(code) if req not in completed_set]
    return True if not missing else missing


def add_request(student: str, code: str) -> None:
    """Task 3: Enqueue a (student, course_code) enrolment request."""
    requests.append((student, code))
    print(f"Queued request: ({student}, {code})")


def process_next_request() -> bool:
    """Task 3: Process oldest request; approve if eligible or print missing prereqs."""
    if not requests:
        print("No pending enrolment requests.")
        return False

    student, code = requests.popleft()
    completed = approved_courses.get(student, [])
    if code in completed:
        print(f"Skipped ({student}, {code}): already enrolled.")
        return False

    eligibility = can_enrol(code, completed)
    if eligibility is True:
        approved_courses.setdefault(student, []).append(code)
        history.append((student, code))
        print(f"Approved: {student} enrolled in {code}")
        return True

    print(f"Rejected ({student}, {code}): missing prerequisites {eligibility}")
    return False


def undo_last_approval() -> bool:
    """Task 4: Pop latest approved enrolment from history stack and remove from student."""
    if not history:
        print("Nothing to undo.")
        return False

    student, code = history.pop()
    student_list = approved_courses.get(student, [])
    if code in student_list:
        student_list.remove(code)
    print(f"Undid approval: removed {code} from {student}")
    return True


def show_student_courses(student: str) -> list[str]:
    """Return and print a student's approved courses."""
    courses_list = approved_courses.get(student, [])
    print(f"{student}'s approved courses: {courses_list}")
    return courses_list
