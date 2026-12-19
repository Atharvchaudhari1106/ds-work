"""Password Checker & String Utilities (Session 8: String Basics & Manipulation).

Implements:
1. strength(password) — scores length, upper, lower, digit, and special symbol
2. mask_password(password) — masks middle characters with slicing and '*' repetition
3. suggest_username(full_name) — builds 'first.last' lowercase username
"""

SPECIAL_SYMBOLS = "@#$%&*!"


def strength(password: str) -> str:
    """Task 1: Return 'Weak' (0-2), 'Medium' (3-4), or 'Strong' (5)."""
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch in SPECIAL_SYMBOLS:
            has_symbol = True

    points = int(len(password) >= 8) + int(has_upper) + int(has_lower) + int(has_digit) + int(has_symbol)

    if points <= 2:
        return "Weak"
    if points <= 4:
        return "Medium"
    return "Strong"


def mask_password(password: str) -> str:
    """Task 2: Show first 2 and last 2 chars with '*' in between (all '*' if len < 5)."""
    if len(password) < 5:
        return "*" * len(password)
    return password[:2] + ("*" * (len(password) - 4)) + password[-2:]


def suggest_username(full_name: str) -> str:
    """Task 3: Return lowercase first and last name joined by '.'."""
    parts = full_name.lower().split()
    if not parts:
        return ""
    if len(parts) == 1:
        return parts[0]
    return ".".join([parts[0], parts[-1]])


def main() -> None:
    """Task 4: Interactive menu for password and username utilities."""
    while True:
        print("\n--- Password Checker Menu (Session 8) ---")
        print("1. Check password strength")
        print("2. Show masked password")
        print("3. Suggest username")
        print("0. Exit")

        choice = input("Choose an option (0-3): ").strip()

        if choice == "0":
            print("Exiting Password Checker.")
            break
        elif choice == "1":
            pw = input("Enter password: ")
            print(f"Strength of '{pw}': {strength(pw)}")
        elif choice == "2":
            pw = input("Enter password: ")
            print(f"Masked password: {mask_password(pw)}")
        elif choice == "3":
            name = input("Enter full name: ")
            print(f"Suggested username: {suggest_username(name)}")
        else:
            print("Invalid option. Please choose 0-3.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Menu Outputs (Tasks 1-4)
# ==============================================================================
# Option 1 — strength(password):
# Strength of 'abc': Weak
# Strength of 'Ahmedabad1': Medium
# Strength of 'Tops@2026x': Strong
#
# Option 2 — mask_password(password):
# Masked password ('Tops@2026x'): To******6x
# Masked password ('abc'): ***
#
# Option 3 — suggest_username(full_name):
# Suggested username ('  Riya Patel  '): riya.patel
# Suggested username ('KARAN   mehta'): karan.mehta

