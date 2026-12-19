"""Course Catalog (Session 29: DSA Mini Project).

Maintains a dictionary of fictional college courses and a prerequisite
adjacency list (with at least 6 courses, 5+ links, and a 3-course chain).
"""

courses: dict[str, dict[str, object]] = {
    "CS101": {"title": "Intro to Programming", "credits": 4},
    "CS102": {"title": "Data Structures", "credits": 4},
    "CS201": {"title": "Algorithms", "credits": 4},
    "MA101": {"title": "Discrete Mathematics", "credits": 3},
    "DS101": {"title": "Python for Data Science", "credits": 4},
    "DS201": {"title": "Machine Learning", "credits": 4},
}

# Adjacency list: course_code -> list of direct prerequisite course codes
# Includes 3-course chain: CS101 -> CS102 -> CS201 (6 total links)
prerequisites: dict[str, list[str]] = {
    "CS101": [],
    "CS102": ["CS101"],
    "CS201": ["CS102"],
    "MA101": [],
    "DS101": ["CS101"],
    "DS201": ["CS102", "MA101", "DS101"],
}


def add_course(code: str, title: str, credits: int, prereqs: list[str]) -> None:
    """Task 1: Add a course and its direct prerequisites to the catalog."""
    courses[code] = {"title": title, "credits": credits}
    prerequisites[code] = list(prereqs)


if __name__ == "__main__":
    print("Initial courses:", list(courses.keys()))
    add_course("CS301", "Graph Analytics", 3, ["CS201"])
    print("After adding CS301:", courses["CS301"], "prereqs=", prerequisites["CS301"])
