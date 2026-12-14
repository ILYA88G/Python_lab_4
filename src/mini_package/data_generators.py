import random


def generate_random_data(size: int, seed: int = 67) -> list[int]:
    """Generate a list of random integers"""
    if type(size) is not int:
        raise TypeError("Size must be an integer")

    if size < 0:
        raise ValueError("Size must be non-negative")

    if type(seed) is not int:
        raise TypeError("Seed must be an integer")

    generator = random.Random(seed)

    return [generator.randint(-1000, 1000) for I in range(size)]


def generate_sorted_data(size: int, seed: int = 67) -> list[int]:
    """Generate a sorted list of integers"""
    numbers = generate_random_data(size, seed)

    return sorted(numbers)


def generate_reverse_sorted_data(size: int, seed: int = 67) -> list[int]:
    """Generate a reverse sorted list of integers"""
    numbers = generate_random_data(size, seed)

    return sorted(numbers, reverse=True)


def generate_nearly_sorted_data(size: int, seed: int = 67) -> list[int]:
    """Generate a nearly sorted list of integers"""
    numbers = generate_sorted_data(size, seed)
    generator = random.Random(seed)

    if size < 2:
        return numbers

    swaps = max(1, size // 10)

    for i in range(swaps):
        k1, k2 = generator.sample(range(size), 2)
        numbers[k1], numbers[k2] = numbers[k2], numbers[k1]

    return numbers


def generate_duplicates_data(size: int, seed: int = 67) -> list[int]:
    """Generate a list with many duplicate values"""
    numbers = generate_random_data(size, seed)

    return [number % 4 for number in numbers]
