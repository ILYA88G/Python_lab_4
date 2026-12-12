def _validate_input(number: int) -> None:
    """Processing input validation"""
    if type(number) is not int:
        raise TypeError("Number must be an integer")
    if number < 0:
        raise ValueError("Number must be non-negative")


def fibonacci_iterative(number: int) -> int:
    """Fibonacci numbers calculation with iteration method"""
    _validate_input(number)

    number_1, number_2 = 0, 1

    for i in range(number):
        number_1, number_2 = number_2, number_1 + number_2

    return number_1


def fibonacci_recursive(number: int) -> int:
    """Fibonacci numbers calculation with recursion method"""
    _validate_input(number)

    def recursion_method(number: int) -> int:
        if number < 2:
            return number

        return recursion_method(number - 1) + recursion_method(number - 2)

    return recursion_method(number)
