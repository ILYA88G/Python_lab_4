
from collections.abc import Callable

import pytest

from mini_package.fibonacci import fibonacci_iterative, fibonacci_recursive


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (5, 5),
        (7, 13),
        (10, 55),
        (15, 610),
    ],
)
def test_fibonacci_correct_values(
    function: Callable[[int], int],
    number: int,
    expected: int,
) -> None:
    """Check Fibonacci results for valid input values."""
    assert function(number) == expected


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    "number",
    [-1, -8],
)
def test_fibonacci_negative_input(
    function: Callable[[int], int],
    number: int,
) -> None:
    """Check that negative numbers raise ValueError."""
    with pytest.raises(ValueError):
        function(number)


@pytest.mark.parametrize(
    "function",
    [fibonacci_iterative, fibonacci_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    "number",
    [4.5, "10", None, True],
)
def test_fibonacci_invalid_type(
    function: Callable[[int], int],
    number: object,
) -> None:
    """Check that non-integer input raises TypeError."""
    with pytest.raises(TypeError):
        function(number)
