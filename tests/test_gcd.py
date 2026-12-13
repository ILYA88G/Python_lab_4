
from collections.abc import Callable

import pytest

from mini_package.gcd import gcd_iterative, gcd_recursive


@pytest.mark.parametrize(
    "function",
    [gcd_iterative, gcd_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    ("number_1", "number_2", "expected"),
    [
        (48, 18, 6),
        (18, 48, 6),
        (12, 6, 6),
        (7, 7, 7),
        (13, 17, 1),
        (1, 29, 1),
        (0, 0, 0),
        (0, 9, 9),
        (9, 0, 9),
        (-48, 18, 6),
        (48, -18, 6),
        (-48, -18, 6),
        (0, -9, 9),
        (-9, 0, 9),
        (270, 192, 6),
    ],
)
def test_gcd_correct_values(
    function: Callable[[int, int], int],
    number_1: int,
    number_2: int,
    expected: int,
) -> None:
    """Check GCD results for valid integer inputs."""
    assert function(number_1, number_2) == expected


@pytest.mark.parametrize(
    "function",
    [gcd_iterative, gcd_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    ("number_1", "number_2"),
    [
        (3.5, 2),
        (12, 2.0),
        ("12", 6),
        (12, "6"),
        (None, 5),
        (5, None),
        (True, 6),
        (6, False),
    ],
)
def test_gcd_invalid_types(
    function: Callable[..., int],
    number_1: object,
    number_2: object,
) -> None:
    """Check that non-integer arguments raise TypeError."""
    with pytest.raises(TypeError):
        function(number_1, number_2)
