"""Meter Analyser (Session 27: Mini Problem Solving Session).

Combines four DSA problem-solving patterns on smart electricity meter data:
1. biggest_jump(readings) — single-pass day-to-day difference scan
2. clean_meter_id(raw) & is_valid_meter_id(meter_id) — string normalization & checks
3. group_readings(records) — dictionary grouping without defaultdict
4. find_feeder_pair(loads, target) — one-pass complement lookup via dict
"""

DEFAULT_READINGS = [100, 112, 130, 141, 170, 175, 200, 206, 260, 270, 281, 290]

DEFAULT_RECORDS: list[tuple[str, int]] = [
    ("GJ-0045", 12),
    ("GJ-0102", 18),
    ("GJ-0218", 9),
    ("GJ-0309", 24),
    ("GJ-0045", 15),
    ("GJ-0102", 21),
    ("GJ-0218", 11),
    ("GJ-0309", 19),
    ("GJ-0045", 14),
    ("GJ-0102", 16),
    ("GJ-0218", 13),
    ("GJ-0309", 27),
]

DEFAULT_LOADS = [120, 340, 95, 410, 60, 275]


def biggest_jump(readings: list[int]) -> tuple[int, int] | None:
    """Task 1: Return (1-based reading number, jump units) for largest increase."""
    if len(readings) < 2:
        print("Need at least 2 readings")
        return None

    best_reading = 2
    best_jump = readings[1] - readings[0]

    for i in range(1, len(readings)):
        jump = readings[i] - readings[i - 1]
        if jump > best_jump:
            best_jump = jump
            best_reading = i + 1

    return best_reading, best_jump


def clean_meter_id(raw: str) -> str:
    """Task 2: Normalize raw meter ID text (e.g. '  gj-0045  ' or 'Gj 0045' -> 'GJ-0045')."""
    text = raw.strip().upper()
    if "-" in text:
        parts = [p.strip() for p in text.split("-")]
        return "-".join(parts)
    return "-".join(text.split())


def is_valid_meter_id(meter_id: str) -> bool:
    """Task 2: Accept exactly 2 letters, a hyphen, and 4 digits (no regex)."""
    if len(meter_id) != 7 or meter_id[2] != "-":
        return False
    prefix = meter_id[:2]
    digits = meter_id[3:]
    return prefix.isascii() and prefix.isalpha() and digits.isascii() and digits.isdigit()


def group_readings(records: list[tuple[str, int]]) -> dict[str, list[int]]:
    """Task 3: Group (meter_id, units) tuples into {meter_id: [units...]} without defaultdict."""
    grouped: dict[str, list[int]] = {}
    for meter_id, units in records:
        if meter_id not in grouped:
            grouped[meter_id] = []
        grouped[meter_id].append(units)
    return grouped


def summarize_grouped_readings(records: list[tuple[str, int]]) -> None:
    """Task 3: Print each meter's total units and the meter with the highest total."""
    grouped = group_readings(records)
    top_meter = ""
    top_total = -1

    for meter_id, units_list in grouped.items():
        meter_total = 0
        for u in units_list:
            meter_total += u
        print(f"  {meter_id}: {units_list} -> total = {meter_total} units")
        if meter_total > top_total:
            top_total = meter_total
            top_meter = meter_id

    if top_meter:
        print(f"Highest usage meter: {top_meter} ({top_total} units)")


def find_feeder_pair(loads: list[int], target: int) -> tuple[int, int] | None:
    """Task 4: One-pass complement lookup returning 0-based positions, or None."""
    seen: dict[int, int] = {}
    for idx, load in enumerate(loads):
        needed = target - load
        if needed in seen:
            return seen[needed], idx
        seen[load] = idx
    return None


def run_all_tests() -> None:
    """Run all Session 27 verification cases (Tasks 1-4)."""
    print("=== Task 1: biggest_jump ===")
    res = biggest_jump(DEFAULT_READINGS)
    if res is not None:
        print(f"Readings {DEFAULT_READINGS} -> jump of {res[1]} units at reading {res[0]}")
    biggest_jump([100])

    print("\n=== Task 2: clean_meter_id & is_valid_meter_id ===")
    for raw in ("  gj-0045  ", "Gj 0045", "G-045", "GJ-00A5"):
        cleaned = clean_meter_id(raw)
        valid = is_valid_meter_id(cleaned)
        print(f"'{raw}' -> '{cleaned}' | valid={valid}")

    print("\n=== Task 3: group_readings (12 records, 4 meters) ===")
    summarize_grouped_readings(DEFAULT_RECORDS)

    print("\n=== Task 4: find_feeder_pair ===")
    print(f"Loads {DEFAULT_LOADS}, target=470  -> {find_feeder_pair(DEFAULT_LOADS, 470)}")
    print(f"Loads {DEFAULT_LOADS}, target=1000 -> {find_feeder_pair(DEFAULT_LOADS, 1000)}")


def main() -> None:
    """Task 4: Interactive menu for all four meter analyses."""
    while True:
        print("\n--- Smart Meter Analyser Menu (Session 27) ---")
        print("1. Biggest day-to-day reading jump")
        print("2. Clean & validate meter ID")
        print("3. Group meter readings & find highest total")
        print("4. Find feeder pair matching target load")
        print("5. Run all Tasks 1-4 test cases")
        print("0. Exit")

        choice = input("Choose an option (0-5): ").strip()

        if choice == "0":
            print("Exiting Meter Analyser.")
            break

        elif choice == "1":
            raw = input("Enter comma-separated cumulative readings (or blank for default): ").strip()
            readings = [int(x.strip()) for x in raw.split(",") if x.strip()] if raw else DEFAULT_READINGS
            res = biggest_jump(readings)
            if res is not None:
                print(f"Largest increase: {res[1]} units at reading {res[0]}")

        elif choice == "2":
            raw_id = input("Enter raw meter ID: ")
            cleaned = clean_meter_id(raw_id)
            print(f"Cleaned: '{cleaned}' | Valid: {is_valid_meter_id(cleaned)}")

        elif choice == "3":
            print("Grouping 12 default records across 4 meters:")
            summarize_grouped_readings(DEFAULT_RECORDS)

        elif choice == "4":
            raw = input("Enter comma-separated loads (or blank for default): ").strip()
            loads = [int(x.strip()) for x in raw.split(",") if x.strip()] if raw else DEFAULT_LOADS
            target = int(input("Enter target load: ").strip())
            pair = find_feeder_pair(loads, target)
            print(f"Feeder pair for target {target}: {pair}")

        elif choice == "5":
            run_all_tests()

        else:
            print("Invalid option. Please choose 0-5.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# === Task 1: biggest_jump ===
# Readings [100, 112, 130, 141, 170, 175, 200, 206, 260, 270, 281, 290] -> jump of 54 units at reading 9
# [100] -> Need at least 2 readings
#
# === Task 2: clean_meter_id & is_valid_meter_id ===
# '  gj-0045  ' -> 'GJ-0045' | valid=True
# 'Gj 0045'     -> 'GJ-0045' | valid=True
# 'G-045'       -> 'G-045'   | valid=False
# 'GJ-00A5'     -> 'GJ-00A5' | valid=False
#
# === Task 3: group_readings (12 records, 4 meters) ===
#   GJ-0045: [12, 15, 14] -> total = 41 units
#   GJ-0102: [18, 21, 16] -> total = 55 units
#   GJ-0218: [9, 11, 13] -> total = 33 units
#   GJ-0309: [24, 19, 27] -> total = 70 units
# Highest usage meter: GJ-0309 (70 units)
#
# === Task 4: find_feeder_pair ===
# Loads [120, 340, 95, 410, 60, 275], target=470  -> (3, 4)
# Loads [120, 340, 95, 410, 60, 275], target=1000 -> None

