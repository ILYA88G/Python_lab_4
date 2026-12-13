import math


def _validate_input(numbers: list[int | float]) -> None:
    """Validate the input list for sorting"""
    if not isinstance(numbers, list):
        raise TypeError("Input must be a list")

    for number in numbers:
        if type(number) not in (int, float):
            raise TypeError("All elements must be integers or floats")

        if type(number) is float and math.isnan(number):
            raise ValueError("NaN values are not supported")


def bubble_sort(numbers: list[int | float]) -> list[int | float]:
    """Sort a list of numbers using bubble sort"""

    _validate_input(numbers)
    array = numbers.copy()
    n = len(array)

    for i in range(n):
        for j in range(n - (1 + i)):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]

    return array
