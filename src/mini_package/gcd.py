def _validate_input(number_1: int, number_2: int) -> None:
    """Validate input values for GCD calculations"""
    if type(number_1) is not int or type(number_2) is not int:
        raise TypeError("Both numbers must be integers")


def gcd_iterative(number_1: int, number_2: int) -> int:
    """Calculate the greatest common divisor using iteration"""
    _validate_input(number_1, number_2)

    number_1, number_2 = abs(number_1), abs(number_2)

    while number_2 != 0:
        number_1, number_2 = number_2, number_1 % number_2

    return number_1


def gcd_recursive(number_1: int, number_2: int) -> int:
    """Calculate the greatest common divisor using recursion"""
    _validate_input(number_1, number_2)

    number_1, number_2 = abs(number_1), abs(number_2)

    def recursion_method(number_1: int, number_2: int) -> int:
        """Calculate GCD recursively using the Euclidean algorithm"""
        if number_2 == 0:
            return number_1

        return recursion_method(number_2, number_1 % number_2)

    return recursion_method(number_1, number_2)
