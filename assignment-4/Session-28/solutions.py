"""Cinema Mock Round Solutions (Session 28: Mock Coding Session).

Implements three timed DSA problems:
1. missing_seat(sold, n) — O(n) single-pass missing number in 1..n (no sort/nested loops)
2. compress_row(row) — run-length encoding without itertools or regex
3. first_repeated_booking(ids) — first duplicate left-to-right using a set
"""


def missing_seat(sold: list[int], n: int) -> int:
    """Task 2: Return the single unsold seat in 1..n using one pass (no sorting/nested loops)."""
    expected_sum = n * (n + 1) // 2
    sold_sum = 0
    for seat in sold:
        sold_sum += seat
    return expected_sum - sold_sum


def compress_row(row: str) -> str:
    """Task 3: Run-length encode seat letters (e.g. 'AAABBC' -> 'A3B2C1', '' -> '')."""
    if not row:
        return ""

    parts: list[str] = []
    current_char = row[0]
    count = 1

    for ch in row[1:]:
        if ch == current_char:
            count += 1
        else:
            parts.append(f"{current_char}{count}")
            current_char = ch
            count = 1

    parts.append(f"{current_char}{count}")
    return "".join(parts)


def first_repeated_booking(ids: list[str]) -> str | None:
    """Task 4: Return the first booking ID seen twice left-to-right, or None."""
    seen: set[str] = set()
    for booking_id in ids:
        if booking_id in seen:
            return booking_id
        seen.add(booking_id)
    return None
