"""Kirana Bill Stack (Session 15: Stack - Concept & Implementation).

Uses Stack from stack_ds.py to support:
1. Scanning kirana items onto a bill stack with running total
2. Voiding the last item and restoring from voided_items stack
3. Evaluating postfix arithmetic expressions (+, -, *) for totals
"""

import sys

from stack_ds import Stack

# Ensure rupee symbol prints cleanly across Windows consoles
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def evaluate_postfix(expression: str) -> int | None:
    """Task 4: Evaluate a space-separated postfix expression with +, -, * using Stack."""
    tokens = expression.split()
    if not tokens:
        print("Error: Empty postfix expression.")
        return None

    eval_stack = Stack()
    for token in tokens:
        if token in {"+", "-", "*"}:
            if eval_stack.size() < 2:
                print(f"Error: Invalid postfix expression '{expression}' (insufficient operands for '{token}').")
                return None
            right = eval_stack.pop()
            left = eval_stack.pop()
            if token == "+":
                eval_stack.push(left + right)
            elif token == "-":
                eval_stack.push(left - right)
            else:
                eval_stack.push(left * right)
        else:
            try:
                eval_stack.push(int(token))
            except ValueError:
                print(f"Error: Invalid token '{token}' in expression '{expression}'.")
                return None

    if eval_stack.size() != 1:
        print(f"Error: Invalid postfix expression '{expression}' (too many operands).")
        return None

    return eval_stack.pop()


def show_bill(bill_stack: Stack, running_total: int) -> None:
    """Print current scanned items and the running bill total."""
    items = bill_stack.to_list()
    print(f"Bill items ({len(items)}): {items} | Running total: ₹{running_total}")


def main() -> None:
    """Interactive menu for kirana billing stack, void/restore, and postfix eval."""
    bill_stack = Stack()
    voided_items = Stack()
    running_total = 0

    while True:
        print("\n--- Kirana Bill Stack Menu (Session 15) ---")
        print("1. Scan item (name & price)")
        print("2. Void last item")
        print("3. Restore last voided item")
        print("4. Evaluate postfix expression (+, -, *)")
        print("5. Show current bill")
        print("0. Exit")

        choice = input("Choose an option (0-5): ").strip()

        if choice == "0":
            print(f"Final bill total: ₹{running_total}")
            print("Exiting Kirana Bill Stack.")
            break

        elif choice == "1":
            name = input("Item name: ").strip()
            price = int(input("Item price (₹): ").strip())
            bill_stack.push((name, price))
            running_total += price
            print(f"Scanned '{name}' (₹{price}). Running bill total: ₹{running_total}")

        elif choice == "2":
            if bill_stack.is_empty():
                print("Nothing to void (bill is empty).")
                continue
            name, price = bill_stack.pop()
            voided_items.push((name, price))
            running_total -= price
            print(f"Voided '{name}' (₹{price}). Running bill total: ₹{running_total}")

        elif choice == "3":
            if voided_items.is_empty():
                print("Nothing to restore")
                continue
            name, price = voided_items.pop()
            bill_stack.push((name, price))
            running_total += price
            print(f"Restored '{name}' (₹{price}). Running bill total: ₹{running_total}")

        elif choice == "4":
            expr = input("Enter postfix expression (e.g., 500 250 + 50 -): ").strip()
            result = evaluate_postfix(expr)
            if result is not None:
                print(f"Postfix result for '{expr}': {result}")

        elif choice == "5":
            show_bill(bill_stack, running_total)

        else:
            print("Invalid option. Please choose 0-5.")


if __name__ == "__main__":
    main()

# ==============================================================================
# Observed Outputs (Tasks 1-4)
# ==============================================================================
# Task 1 — stack_ds.py demo:
# Pushed 'Atta' -> size: 1
# Pushed 'Dal' -> size: 2
# Pushed 'Oil' -> size: 3
# Popped 'Oil' -> size: 2
# Popped 'Dal' -> size: 1
#
# Task 2 — Scan 5, Void 2, Scan 1:
# Scanned 'Atta' (₹250). Running bill total: ₹250
# Scanned 'Toor Dal' (₹140). Running bill total: ₹390
# Scanned 'Mustard Oil' (₹180). Running bill total: ₹570
# Scanned 'Sugar' (₹45). Running bill total: ₹615
# Scanned 'Tea' (₹120). Running bill total: ₹735
# Voided 'Tea' (₹120). Running bill total: ₹615
# Voided 'Sugar' (₹45). Running bill total: ₹570
# Scanned 'Rice' (₹300). Running bill total: ₹870
# Bill items (4): [('Atta', 250), ('Toor Dal', 140), ('Mustard Oil', 180), ('Rice', 300)] | Running total: ₹870
#
# Task 3 — Void, Void, Restore, Restore, Restore:
# Voided 'Oil' (₹180). Running bill total: ₹390
# Voided 'Dal' (₹140). Running bill total: ₹250
# Restored 'Dal' (₹140). Running bill total: ₹390
# Restored 'Oil' (₹180). Running bill total: ₹570
# Nothing to restore
#
# Task 4 — evaluate_postfix(expression):
# Postfix result for '500 250 + 50 -': 700
# Postfix result for '20 3 * 5 +': 65
# Error: Invalid postfix expression '5 +' (insufficient operands for '+').

