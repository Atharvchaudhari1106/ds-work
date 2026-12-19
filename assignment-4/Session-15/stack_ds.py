"""Stack Data Structure (Session 15: Stack - Concept & Implementation).

Provides a list-backed Stack class with push, pop, peek, is_empty, and size.
"""


class Stack:
    """LIFO stack implemented using a Python list."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        """Push an item onto the top of the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item; raise IndexError if empty."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it; raise IndexError if empty."""
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Return True if the stack has no items."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items currently on the stack."""
        return len(self._items)

    def to_list(self) -> list:
        """Return a shallow copy of stack items from bottom to top."""
        return list(self._items)


if __name__ == "__main__":
    demo = Stack()
    for item in ("Atta", "Dal", "Oil"):
        demo.push(item)
        print(f"Pushed '{item}' -> size: {demo.size()}")

    for _ in range(2):
        popped = demo.pop()
        print(f"Popped '{popped}' -> size: {demo.size()}")
