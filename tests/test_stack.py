import pytest

from mini_package.stack import Stack


@pytest.mark.parametrize(
    "item",
    [
        10,
        -5,
        3.14,
        "hello",
        True,
        None,
        [1, 2, 3],
        {"a": 1},
    ],
)
def test_stack_push_and_pop(item: object) -> None:
    """Check adding and removing different types of items"""
    stack = Stack()

    stack.push(item)

    assert stack.pop() is item


def test_stack_lifo() -> None:
    """Check that items are removed in LIFO order"""
    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    assert stack.pop() == 30
    assert stack.pop() == 20
    assert stack.pop() == 10


def test_stack_pop_empty() -> None:
    """Check that popping from an empty stack raises IndexError"""
    stack = Stack()

    with pytest.raises(IndexError, match="Stack is empty"):
        stack.pop()


def test_stack_pop_after_emptying() -> None:
    """Check that popping all items leaves the stack empty"""
    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert stack.pop() == 20
    assert stack.pop() == 10

    with pytest.raises(IndexError):
        stack.pop()


def test_stack_push_after_emptying() -> None:
    """Check that items can be added after emptying the stack"""
    stack = Stack()

    stack.push(10)
    assert stack.pop() == 10

    stack.push(20)
    assert stack.pop() == 20


def test_stack_duplicate_values() -> None:
    """Check that duplicate values are stored separately"""
    stack = Stack()

    stack.push(5)
    stack.push(5)
    stack.push(10)

    assert stack.pop() == 10
    assert stack.pop() == 5
    assert stack.pop() == 5


def test_stack_independent_instances() -> None:
    """Check that different stack instances are independent"""
    stack_1 = Stack()
    stack_2 = Stack()

    stack_1.push(10)
    stack_2.push(20)

    assert stack_1.pop() == 10
    assert stack_2.pop() == 20


def test_stack_push_return_value() -> None:
    """Check that push returns None"""
    stack = Stack()

    assert stack.push(10) is None
    assert stack.pop() == 10


def test_stack_peek() -> None:
    """Check that peek returns the top item without removing it"""
    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert stack.peek() == 20
    assert stack.peek() == 20
    assert stack.pop() == 20
    assert stack.peek() == 10


def test_stack_peek_empty() -> None:
    """Check that peeking at an empty stack raises IndexError"""
    stack = Stack()

    with pytest.raises(IndexError, match="Stack is empty"):
        stack.peek()


def test_stack_peek_after_emptying() -> None:
    """Check that peeking after removing all items raises IndexError"""
    stack = Stack()

    stack.push(10)
    stack.pop()

    with pytest.raises(IndexError):
        stack.peek()


def test_stack_is_empty() -> None:
    """Check empty state before and after stack operations"""
    stack = Stack()

    assert stack.is_empty() is True

    stack.push(10)

    assert stack.is_empty() is False

    stack.pop()

    assert stack.is_empty() is True


def test_stack_len() -> None:
    """Check stack length after adding and removing items"""
    stack = Stack()

    assert len(stack) == 0

    stack.push(10)
    assert len(stack) == 1

    stack.push(20)
    assert len(stack) == 2

    stack.pop()
    assert len(stack) == 1

    stack.pop()
    assert len(stack) == 0


def test_stack_len_independent_instances() -> None:
    """Check that stack instances have independent lengths"""
    stack_1 = Stack()
    stack_2 = Stack()

    stack_1.push(10)
    stack_1.push(20)
    stack_2.push(30)

    assert len(stack_1) == 2
    assert len(stack_2) == 1


def test_stack_mixed_operations() -> None:
    """Check stack behavior with different operations"""
    stack = Stack()

    assert stack.is_empty() is True
    assert len(stack) == 0

    stack.push("first")
    stack.push("second")

    assert stack.peek() == "second"
    assert len(stack) == 2

    assert stack.pop() == "second"
    assert stack.peek() == "first"
    assert stack.is_empty() is False

    assert stack.pop() == "first"
    assert stack.is_empty() is True
    assert len(stack) == 0


def test_stack_bool() -> None:
    """Check the boolean value of empty and non-empty stacks"""
    stack = Stack()

    assert bool(stack) is False

    stack.push(10)

    assert bool(stack) is True

    stack.pop()

    assert bool(stack) is False
