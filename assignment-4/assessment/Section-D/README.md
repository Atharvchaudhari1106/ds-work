# Section D — AI-Augmented Learning (Python • Data Structure and Algorithm • M1-A1)

---

## 1. Exact Prompt Given to the AI Tool

> "Write a Python 3 program that takes a list of delivery durations (in minutes) collected over the past week and a threshold (default 30). Compute the average delivery time, find the longest streak of consecutive on-time deliveries (delivery time under the threshold) using list indices, handle an empty list without crashing, and print the average, longest streak length, and the start and end indices of that streak."

---

## 2. AI's Original Code vs. Corrected Version

### AI's Original Code ([`ai_original.py`](./ai_original.py))

```python
def analyze_deliveries(durations, threshold=30):
    if not durations:
        print("No deliveries recorded.")
        return

    avg_time = sum(durations) / len(durations)

    curr_len = 0
    curr_start = 0
    best_len = 0
    best_start = 0
    best_end = 0

    for i, time in enumerate(durations):
        if time <= threshold:
            if curr_len == 0:
                curr_start = i
            curr_len += 1
        else:
            if curr_len > best_len:
                best_len = curr_len
                best_start = curr_start
                best_end = i - 1
            curr_len = 0

    print(f"Average delivery time: {avg_time:.2f} mins")
    print(f"Longest on-time streak: {best_len}")
    print(f"Streak indices: {best_start} to {best_end}")
```

### Corrected Version ([`corrected_solution.py`](./corrected_solution.py))

```python
def analyze_deliveries(
    durations: list[float],
    threshold: float = 30.0,
) -> tuple[float | None, int, int | None, int | None]:
    if not durations:
        print("No deliveries recorded (empty list).")
        return (None, 0, None, None)

    for duration in durations:
        if duration < 0:
            raise ValueError(f"Delivery duration cannot be negative: {duration}")

    avg_time = sum(durations) / len(durations)

    curr_len = 0
    curr_start = 0
    best_len = 0
    best_start: int | None = None
    best_end: int | None = None

    for idx, duration in enumerate(durations):
        if duration < threshold:
            if curr_len == 0:
                curr_start = idx
            curr_len += 1
            if curr_len > best_len:
                best_len = curr_len
                best_start = curr_start
                best_end = idx
        else:
            curr_len = 0

    print(f"Average delivery time: {avg_time:.2f} mins")
    print(f"Longest on-time streak (< {threshold} mins): {best_len}")
    if best_start is not None and best_end is not None:
        print(f"Streak indices: {best_start} to {best_end}")
    else:
        print("Streak indices: None (no deliveries under threshold)")

    return (avg_time, best_len, best_start, best_end)
```

---

## 3. Explanation of Changes (3–4 Lines)

The AI's original code only updated `best_len` inside the `else` branch, so any longest streak reaching the end of the list (e.g., `[42, 20, 22, 18, 25]`) was completely missed. It also initialized `best_start` and `best_end` to `0`, falsely reporting indices `0 to 0` when zero deliveries were on time, and used `<= threshold` instead of strictly under `< threshold`. Moving the best-streak update into the on-time branch, defaulting indices to `None`, enforcing `< threshold`, and rejecting negative durations fixed all edge cases.
