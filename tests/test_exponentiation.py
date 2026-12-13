
from collections.abc import Callable

import pytest

from mini_package.fast_exponentiation import (
    fast_exponentiation_iterative,
    fast_exponentiation_recursive,
)


@pytest.mark.parametrize(
    "function",
    [fast_exponentiation_iterative, fast_exponentiation_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    ("number", "power", "expected"),
    [
        (2, 0, 1),
        (0, 0, 1),
        (0, 5, 0),
        (2, 1, 2),
        (2, 2, 4),
        (2, 3, 8),
        (2, 10, 1024),
        (3, 5, 243),
        (-2, 3, -8),
        (-2, 4, 16),
        (-1, 15, -1),
        (1, 1000, 1),
        (2, 64, 2**64),
    ],
)
def test_fast_exponentiation_correct_values(
    function: Callable[[int | float, int], int | float],
    number: int,
    power: int,
    expected: int,
) -> None:
    """Check exponentiation results for integer bases."""
    assert function(number, power) == expected


@pytest.mark.parametrize(
    "function",
    [fast_exponentiation_iterative, fast_exponentiation_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    ("number", "power", "expected"),
    [
        (0.5, 3, 0.125),
        (2.5, 3, 15.625),
        (-1.5, 2, 2.25),
        (0.1, 2, 0.01),
    ],
)
def test_fast_exponentiation_float_values(
    function: Callable[[int | float, int], int | float],
    number: float,
    power: int,
    expected: float,
) -> None:
    """Check exponentiation results for floating-point bases."""
    assert function(number, power) == pytest.approx(expected)


@pytest.mark.parametrize(
    "function",
    [fast_exponentiation_iterative, fast_exponentiation_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    "number",
    ["2", None, True, [2], 2 + 3j],
)
def test_fast_exponentiation_invalid_base(
    function: Callable[..., int | float],
    number: object,
) -> None:
    """Check that invalid base types raise TypeError."""
    with pytest.raises(TypeError):
        function(number, 3)


@pytest.mark.parametrize(
    "function",
    [fast_exponentiation_iterative, fast_exponentiation_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    "power",
    [2.5, "3", None, True, [3]],
)
def test_fast_exponentiation_invalid_power_type(
    function: Callable[..., int | float],
    power: object,
) -> None:
    """Check that non-integer exponents raise TypeError."""
    with pytest.raises(TypeError):
        function(2, power)


@pytest.mark.parametrize(
    "function",
    [fast_exponentiation_iterative, fast_exponentiation_recursive],
    ids=["iterative", "recursive"],
)
@pytest.mark.parametrize(
    "power",
    [-1, -3, -10],
)
def test_fast_exponentiation_negative_power(
    function: Callable[[int | float, int], int | float],
    power: int,
) -> None:
    """Check that negative exponents raise ValueError."""
    with pytest.raises(ValueError):
        function(2, power)
