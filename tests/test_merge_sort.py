
import pytest

from mini_package.merge_sort import merge_sort


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], []),
        ([7], [7]),
        ([2, 1], [1, 2]),
        ([1, 2], [1, 2]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5]),
        ([5, 1, 4, 2, 8], [1, 2, 4, 5, 8]),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        ([9, 9, 9], [9, 9, 9]),
        ([-5, 2, -1, 0], [-5, -1, 0, 2]),
        ([-3, -7, -2], [-7, -3, -2]),
        ([2.5, 1, 3.2], [1, 2.5, 3.2]),
        ([0.0, -0.5, 1.5, 2], [-0.5, 0.0, 1.5, 2]),
    ],
)
def test_merge_sort_correct_values(
    numbers: list[int | float],
    expected: list[int | float],
) -> None:
    """Check sorting results for valid input lists"""
    assert merge_sort(numbers) == expected


@pytest.mark.parametrize(
    "numbers",
    [
        [],
        [4, 1, 3, 2],
        [1, 2, 3],
    ],
)
def test_merge_sort_does_not_modify_input(
    numbers: list[int],
) -> None:
    """Check that sorting does not modify the original list"""
    original = numbers.copy()

    result = merge_sort(numbers)

    assert numbers == original
    assert result is not numbers


@pytest.mark.parametrize(
    "numbers",
    [
        (3, 1, 2),
        "321",
        None,
        42,
        {"a": 1},
    ],
)
def test_merge_sort_invalid_collection(
    numbers: object,
) -> None:
    """Check that non-list inputs raise TypeError"""
    with pytest.raises(TypeError):
        merge_sort(numbers)


@pytest.mark.parametrize(
    "numbers",
    [
        [1, "2", 3],
        [1, None, 3],
        [True, 2, 3],
        [1, 2 + 3j],
        [[1], 2, 3],
    ],
)
def test_merge_sort_invalid_elements(
    numbers: list[object],
) -> None:
    """Check that unsupported element types raise TypeError"""
    with pytest.raises(TypeError):
        merge_sort(numbers)


@pytest.mark.parametrize(
    "numbers",
    [
        [float("nan")],
        [1, float("nan"), 3],
        [3, 2, float("nan")],
    ],
)
def test_merge_sort_nan_values(
    numbers: list[float],
) -> None:
    """Check that NaN values raise ValueError"""
    with pytest.raises(ValueError):
        merge_sort(numbers)


def test_merge_sort_stability() -> None:
    """Check that equal values preserve their original order"""
    numbers = [2.0, 1, 2, 1.0]

    result = merge_sort(numbers)

    assert [(type(value), value) for value in result] == [
        (int, 1),
        (float, 1.0),
        (float, 2.0),
        (int, 2),
    ]


def test_merge_sort_large_list() -> None:
    """Check sorting results for a large list"""
    numbers = list(range(1000, -1, -1))

    assert merge_sort(numbers) == sorted(numbers)
