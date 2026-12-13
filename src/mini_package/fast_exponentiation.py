
def _validate_input(number: int | float, power: int) -> None:
    """Validate the base and exponent for fast exponentiation"""
    if type(number) not in (int, float):
        raise TypeError("Number must be an integer or float")

    if type(power) is not int:
        raise TypeError("Power must be an integer")

    if power < 0:
        raise ValueError("Power must be non-negative")


def fast_exponentiation_iterative(
    number: int | float, power: int
) -> int | float:
    """Calculate a power using iterative exponentiation by squaring"""
    _validate_input(number, power)

    result = 1

    while power > 0:
        if power % 2 == 1:
            result *= number

        number *= number
        power //= 2

    return result


def fast_exponentiation_recursive(
    number: int | float, power: int
) -> int | float:
    """Calculate a power using recursive exponentiation by squaring"""
    _validate_input(number, power)

    def recursion_method(
        number: int | float, power: int
    ) -> int | float:
        """Calculate a power recursively using the half-power result"""
        if power == 0:
            return 1

        if power == 1:
            return number

        number_in_half_power = recursion_method(number, power // 2)

        if power % 2 == 0:
            return number_in_half_power * number_in_half_power

        return number_in_half_power * number_in_half_power * number

    return recursion_method(number, power)
