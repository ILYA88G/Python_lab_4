
from collections.abc import Callable

import pytest

from mini_package.stairs import stairs_iterative, stairs_recursive


@pytest.mark.parametrize(
    "function",
    [stairs_iterative, stairs_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 5),
        (5, 8),
        (7, 21),
        (10, 89),
        (15, 987),
    ],
)
def test_stairs_correct_values(
    function: Callable[[int], int],
    number: int,
    expected: int,
) -> None:
    """Check the number of ways to climb stairs for valid inputs."""
    assert function(number) == expected


@pytest.mark.parametrize(
    "function",
    [stairs_iterative, stairs_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    "number",
    [-1, -4],
)
def test_stairs_negative_input(
    function: Callable[[int], int],
    number: int,
) -> None:
    """Check that negative numbers raise ValueError."""
    with pytest.raises(ValueError):
        function(number)


@pytest.mark.parametrize(
    "function",
    [stairs_iterative, stairs_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    "number",
    [2.5, "5", None, True, [1, 2]],
)
def test_stairs_invalid_type(
    function: Callable[..., int],
    number: object,
) -> None:
    """Check that non-integer inputs raise TypeError."""
    with pytest.raises(TypeError):
        function(number)
