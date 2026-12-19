"""Fest Coupon Checker (Session 9: String Problem Solving).

Implements:
1. char_frequency(code) — manual character frequency dictionary
2. is_anagram(code1, code2) — anagram check via frequency dictionaries (ignoring case & spaces)
3. count_pattern(text, pattern) — overlapping, case-insensitive slice search
"""


def char_frequency(code: str) -> dict[str, int]:
    """Task 1: Return a dictionary mapping each character in code to its count."""
    freq: dict[str, int] = {}
    for ch in code:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


def is_anagram(code1: str, code2: str) -> bool:
    """Task 2: Compare frequency dictionaries ignoring case and spaces."""
    norm1 = code1.replace(" ", "").lower()
    norm2 = code2.replace(" ", "").lower()
    return char_frequency(norm1) == char_frequency(norm2)


def count_pattern(text: str, pattern: str) -> int:
    """Task 3: Count overlapping, case-insensitive pattern matches using slicing."""
    if not pattern:
        return 0

    text_lower = text.lower()
    pat_lower = pattern.lower()
    pat_len = len(pat_lower)
    matches = 0

    for i in range(len(text_lower) - pat_len + 1):
        if text_lower[i : i + pat_len] == pat_lower:
            matches += 1

    return matches


def main() -> None:
    """Task 4: Interactive menu validating non-empty input for every option."""
    while True:
        print("\n--- Fest Coupon Checker Menu (Session 9) ---")
        print("1. Character frequency of coupon code")
        print("2. Check if two coupon codes are anagrams")
        print("3. Count pattern occurrences in announcement")
        print("0. Exit")

        choice = input("Choose an option (0-3): ").strip()

        if choice == "0":
            print("Exiting Fest Coupon Checker.")
            break

        elif choice == "1":
            code = input("Enter coupon code: ").strip()
            if not code:
                print("Empty input: please enter a coupon code.")
                continue
            freq = char_frequency(code)
            print(f"Character frequency for '{code}':")
            for ch, cnt in freq.items():
                print(f"  '{ch}': {cnt}")

        elif choice == "2":
            code1 = input("Enter first coupon code: ").strip()
            if not code1:
                print("Empty input: first coupon code cannot be empty.")
                continue
            code2 = input("Enter second coupon code: ").strip()
            if not code2:
                print("Empty input: second coupon code cannot be empty.")
                continue
            result = is_anagram(code1, code2)
            print(f"is_anagram('{code1}', '{code2}') -> {result}")
            if result:
                print("Possible duplicate coupon")
            else:
                print("Not a duplicate coupon")

        elif choice == "3":
            text = input("Enter fest announcement text: ").strip()
            if not text:
                print("Empty input: announcement text cannot be empty.")
                continue
            pattern = input("Enter pattern to count: ").strip()
            if not pattern:
                print("Empty input: pattern cannot be empty.")
                continue
            occurrences = count_pattern(text, pattern)
            print(f"Pattern '{pattern}' appeared {occurrences} time(s)")

        else:
            print("Invalid option. Please choose 0-3.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# Option 1 — char_frequency(code):
# Character frequency for 'TECHFEST2026':
#   'T': 2, 'E': 2, 'C': 1, 'H': 1, 'F': 1, 'S': 1, '2': 2, '0': 1, '6': 1
# Character frequency for 'STAGE24':
#   'S': 1, 'T': 1, 'A': 1, 'G': 1, 'E': 1, '2': 1, '4': 1
# Empty input -> Empty input: please enter a coupon code.
#
# Option 2 — is_anagram(code1, code2):
# is_anagram('STAGE24', 'GATES24') -> True (Possible duplicate coupon)
# is_anagram('TECHFEST', 'FESTTECH') -> True (Possible duplicate coupon)
# is_anagram('TECHFEST', 'TECHFESS') -> False (Not a duplicate coupon)
#
# Option 3 — count_pattern(text, pattern):
# Text: 'Techfest, Culturalfest and Sportsfest passes are sold at the Fest desk', Pattern: 'fest'
#   -> Pattern 'fest' appeared 4 time(s)
# Text: 'aaaa', Pattern: 'aa'
#   -> Pattern 'aa' appeared 3 time(s)

