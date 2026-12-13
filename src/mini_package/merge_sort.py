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


def merge_sort(numbers: list[int | float]) -> list[int | float]:
    """Sort a list of numbers using merge sort"""
    _validate_input(numbers)

    def merge(
        left: list[int | float],
        right: list[int | float],
    ) -> list[int | float]:
        """Merge two sorted lists into one sorted list"""
        result = []
        i, j = 0, 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])

        return result

    def recursion_method(
        array: list[int | float],
    ) -> list[int | float]:
        """Sort a list recursively using merge sort"""
        if len(array) <= 1:
            return array

        middle = len(array) // 2

        left = recursion_method(array[:middle])
        right = recursion_method(array[middle:])

        return merge(left, right)

    return recursion_method(numbers.copy())
