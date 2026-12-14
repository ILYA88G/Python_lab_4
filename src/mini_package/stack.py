class Stack:
    """Implement stack using a Python list"""


    def __init__(self) -> None:
        """Empty stack initialisation"""
        self._items: list[object] = []

    def push(self, item: object) -> None:
        """Adds item to the top of the stack"""
        self._items.append(item)

    def pop(self) -> object:
        """Remove and return the top item"""

        if not self._items:
            raise IndexError("Stack is empty")
        
        return self._items.pop()

    def peek(self) -> object:
        """Returns the top item without removing"""

        if not self._items:
           raise IndexError("Stack is empty")

        return self._items[-1]

    def is_empty(self) -> bool:
        """Checking if stack is empty"""

        return not self._items

    def __len__(self) -> int:
        """Returns stack's length"""
        
        return len(self._items)