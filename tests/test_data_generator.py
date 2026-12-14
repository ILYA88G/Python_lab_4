from collections.abc import Callable

import pytest

from mini_package.data_generators import (
    generate_duplicates_data,
    generate_nearly_sorted_data,
    generate_random_data,
    generate_reverse_sorted_data,
    generate_sorted_data,
)

GENERATORS = [
    generate_random_data,
    generate_sorted_data,
    generate_reverse_sorted_data,
    generate_nearly_sorted_data,
    generate_duplicates_data,
]


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("size", [0, 1, 2, 10, 100, 1000])
def test_generators_size(
    generator: Callable[..., list[int]],
    size: int,
) -> None:
    """Check that generators return lists of the requested size"""
    numbers = generator(size, seed=67)

    assert isinstance(numbers, list)
    assert len(numbers) == size
    assert all(type(number) is int for number in numbers)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("seed", [0, 67, 123])
def test_generators_reproducibility(
    generator: Callable[..., list[int]],
    seed: int,
) -> None:
    """Check that the same seed produces the same data"""
    first = generator(100, seed=seed)
    second = generator(100, seed=seed)

    assert first == second


@pytest.mark.parametrize("generator", GENERATORS)
def test_generators_default_seed(
    generator: Callable[..., list[int]],
) -> None:
    """Check that the default seed is applied correctly"""
    assert generator(100) == generator(100, seed=67)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("size", [-1, -10])
def test_generators_negative_size(
    generator: Callable[..., list[int]],
    size: int,
) -> None:
    """Check that negative sizes raise ValueError"""
    with pytest.raises(ValueError):
        generator(size)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("size", [None, 2.5, "10", True])
def test_generators_invalid_size_type(
    generator: Callable[..., list[int]],
    size: object,
) -> None:
    """Check that invalid size types raise TypeError"""
    with pytest.raises(TypeError):
        generator(size)


@pytest.mark.parametrize("generator", GENERATORS)
@pytest.mark.parametrize("seed", [None, 2.5, "67", True])
def test_generators_invalid_seed_type(
    generator: Callable[..., list[int]],
    seed: object,
) -> None:
    """Check that invalid seed types raise TypeError"""
    with pytest.raises(TypeError):
        generator(10, seed=seed)


def test_generate_random_data() -> None:
    """Check that random data contains values within the expected range"""
    numbers = generate_random_data(1000, seed=67)

    assert all(-1000 <= number <= 1000 for number in numbers)


def test_generate_sorted_data() -> None:
    """Check that generated data is sorted in ascending order"""
    numbers = generate_sorted_data(1000, seed=67)
    original = generate_random_data(1000, seed=67)

    assert numbers == sorted(original)


def test_generate_reverse_sorted_data() -> None:
    """Check that generated data is sorted in descending order"""
    numbers = generate_reverse_sorted_data(1000, seed=67)
    original = generate_random_data(1000, seed=67)

    assert numbers == sorted(original, reverse=True)


@pytest.mark.parametrize("size", [0, 1, 2, 10, 100, 1000])
def test_generate_nearly_sorted_data(size: int) -> None:
    """Check that nearly sorted data preserves values and limits swaps"""
    numbers = generate_nearly_sorted_data(size, seed=67)
    original = generate_sorted_data(size, seed=67)

    assert sorted(numbers) == original

    changed_positions = sum(first != second for first, second in zip(numbers, original))

    if size < 2:
        assert changed_positions == 0
    else:
        swaps = max(1, size // 10)
        assert changed_positions <= 2 * swaps


def test_generate_duplicates_data() -> None:
    """Check that generated data contains a limited range of values"""
    numbers = generate_duplicates_data(1000, seed=67)

    assert all(0 <= number <= 3 for number in numbers)
    assert len(set(numbers)) <= 4
    assert len(set(numbers)) < len(numbers)
