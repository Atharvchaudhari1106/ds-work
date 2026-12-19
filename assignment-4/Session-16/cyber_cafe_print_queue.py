"""Cyber Cafe Print Queue (Session 16: Queue - Concept & deque).

Uses collections.deque (never list.pop(0)) to implement:
1. add_job, serve_next, show_queue with empty-queue reporting
2. waiting_times(queue) — non-destructive wait-time calculation (2 sec/page)
3. round_robin(queue) — 10-page quantum print scheduling
4. Bounded menu queue (max 5 waiting jobs, 'Queue full' on 6th)
"""

from collections import deque

MAX_WAITING_JOBS = 5
SECONDS_PER_PAGE = 2
PAGE_QUANTUM = 10


def add_job(
    queue: deque[tuple[str, int]],
    customer: str,
    pages: int,
    max_size: int | None = MAX_WAITING_JOBS,
) -> bool:
    """Task 1 & 4: Enqueue (customer, pages) if under max_size; else print 'Queue full'."""
    if max_size is not None and len(queue) >= max_size:
        print("Queue full")
        return False
    queue.append((customer, pages))
    print(f"Added job: ({customer}, {pages} pages)")
    return True


def serve_next(queue: deque[tuple[str, int]]) -> tuple[str, int] | None:
    """Task 1: Dequeue and serve the next job with popleft(), or print 'No jobs waiting'."""
    if not queue:
        print("No jobs waiting")
        return None
    job = queue.popleft()
    print(f"Served: {job[0]} ({job[1]} pages)")
    return job


def show_queue(queue: deque[tuple[str, int]]) -> None:
    """Task 1: Display waiting jobs without modifying the queue."""
    if not queue:
        print("No jobs waiting")
        return
    print("Waiting list:", list(queue))


def waiting_times(queue: deque[tuple[str, int]]) -> list[tuple[str, int]]:
    """Task 2: Print each waiting customer's start wait (2 sec/page) without dequeuing."""
    if not queue:
        print("No jobs waiting")
        return []

    elapsed = 0
    results: list[tuple[str, int]] = []
    for customer, pages in queue:
        print(f"{customer} ({pages} pages): waits {elapsed} seconds")
        results.append((customer, elapsed))
        elapsed += pages * SECONDS_PER_PAGE
    return results


def round_robin(queue: deque[tuple[str, int]]) -> list[str]:
    """Task 3: Print up to 10 pages per turn; move remaining pages to back of queue."""
    if not queue:
        print("No jobs waiting")
        return []

    rr_queue = deque(queue)
    service_order: list[str] = []
    step = 1

    print("Round-robin service order (10-page quantum):")
    while rr_queue:
        customer, pages = rr_queue.popleft()
        if pages > PAGE_QUANTUM:
            remaining = pages - PAGE_QUANTUM
            entry = f"{step}. {customer}: printed {PAGE_QUANTUM} pages ({remaining} remaining -> back)"
            print(entry)
            service_order.append(entry)
            rr_queue.append((customer, remaining))
        else:
            entry = f"{step}. {customer}: printed {pages} pages (done)"
            print(entry)
            service_order.append(entry)
        step += 1

    return service_order


def run_task_demos() -> None:
    """Run the specific scenarios from Tasks 1, 2, and 3."""
    print("\n=== Task 1 Demo: Add 6, Serve 3, Empty Check (unbounded) ===")
    q1: deque[tuple[str, int]] = deque()
    for job in [("Asha", 4), ("Bhavin", 7), ("Chirag", 2), ("Dhara", 9), ("Esha", 5), ("Farhan", 3)]:
        add_job(q1, job[0], job[1], max_size=None)
        show_queue(q1)
    for _ in range(3):
        serve_next(q1)
        show_queue(q1)
    for _ in range(4):  # Serve remaining 3 + 1 empty call
        serve_next(q1)

    print("\n=== Task 2 Demo: Waiting Times for 4, 10, 3, 6 Pages ===")
    q2 = deque([("Cust1", 4), ("Cust2", 10), ("Cust3", 3), ("Cust4", 6)])
    waiting_times(q2)
    show_queue(q2)

    print("\n=== Task 3 Demo: Round Robin (Asha 4, Bhavin 25, Chirag 12, Dhara 8) ===")
    q3 = deque([("Asha", 4), ("Bhavin", 25), ("Chirag", 12), ("Dhara", 8)])
    round_robin(q3)


def main() -> None:
    """Task 4: Interactive menu enforcing at most 5 waiting jobs."""
    print_queue: deque[tuple[str, int]] = deque()

    while True:
        print("\n--- Cyber Cafe Print Queue Menu (Session 16) ---")
        print("1. Add job (max 5 waiting)")
        print("2. Serve next job")
        print("3. Show queue")
        print("4. Show waiting times")
        print("5. Run round robin")
        print("6. Run Tasks 1-3 demos")
        print("0. Exit")

        choice = input("Choose an option (0-6): ").strip()

        if choice == "0":
            print("Exiting Cyber Cafe Print Queue.")
            break
        elif choice == "1":
            customer = input("Customer name: ").strip()
            pages = int(input("Number of pages: ").strip())
            add_job(print_queue, customer, pages, max_size=MAX_WAITING_JOBS)
        elif choice == "2":
            serve_next(print_queue)
        elif choice == "3":
            show_queue(print_queue)
        elif choice == "4":
            waiting_times(print_queue)
        elif choice == "5":
            round_robin(print_queue)
        elif choice == "6":
            run_task_demos()
        else:
            print("Invalid option. Please choose 0-6.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# Task 1 Demo (Add 6, Serve 3, Empty Check):
# Added job: (Asha, 4 pages) .. Added job: (Farhan, 3 pages)
# Served: Asha (4 pages) -> Waiting list: [('Bhavin', 7), ('Chirag', 2), ('Dhara', 9), ('Esha', 5), ('Farhan', 3)]
# Served: Bhavin (7 pages) -> Waiting list: [('Chirag', 2), ('Dhara', 9), ('Esha', 5), ('Farhan', 3)]
# Served: Chirag (2 pages) -> Waiting list: [('Dhara', 9), ('Esha', 5), ('Farhan', 3)]
# Served remaining 3 -> No jobs waiting
#
# Task 2 Demo — waiting_times (4, 10, 3, 6 pages):
# Cust1 (4 pages): waits 0 seconds
# Cust2 (10 pages): waits 8 seconds
# Cust3 (3 pages): waits 28 seconds
# Cust4 (6 pages): waits 34 seconds
# Waiting list: [('Cust1', 4), ('Cust2', 10), ('Cust3', 3), ('Cust4', 6)]
#
# Task 3 Demo — round_robin (Asha 4, Bhavin 25, Chirag 12, Dhara 8):
# 1. Asha: printed 4 pages (done)
# 2. Bhavin: printed 10 pages (15 remaining -> back)
# 3. Chirag: printed 10 pages (2 remaining -> back)
# 4. Dhara: printed 8 pages (done)
# 5. Bhavin: printed 10 pages (5 remaining -> back)
# 6. Chirag: printed 2 pages (done)
# 7. Bhavin: printed 5 pages (done)
#
# Task 4 Menu Test (Add 6, Serve 2, Add 1 more):
# Added 5 jobs -> 6th job (Farhan, 15): Queue full
# Served: Asha (4 pages), Served: Bhavin (25 pages)
# Added job: (Farhan, 15 pages)
# Waiting list: [('Chirag', 12), ('Dhara', 8), ('Esha', 6), ('Farhan', 15)]

