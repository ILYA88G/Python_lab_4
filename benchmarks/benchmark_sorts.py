import csv
from pathlib import Path
from statistics import mean
from time import perf_counter

from mini_package.bubble_sort import bubble_sort
from mini_package.data_generators import (
    generate_duplicates_data,
    generate_nearly_sorted_data,
    generate_random_data,
    generate_reverse_sorted_data,
    generate_sorted_data,
)
from mini_package.merge_sort import merge_sort

SIZES = [100, 1000, 10000]
REPEATS = 5
SEED = 67

GENERATORS = {
    "random": generate_random_data,
    "sorted": generate_sorted_data,
    "reverse_sorted": generate_reverse_sorted_data,
    "nearly_sorted": generate_nearly_sorted_data,
    "duplicates": generate_duplicates_data,
}

ALGORITHMS = {
    "bubble_sort": bubble_sort,
    "merge_sort": merge_sort,
}


def run_benchmark() -> None:
    """Measure sorting performance and save results to CSV"""
    output_path = Path(__file__).with_name("results.csv")

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(
            [
                "algorithm",
                "data_type",
                "size",
                "repetition",
                "seed",
                "time_ms",
            ]
        )

        for data_type, generator in GENERATORS.items():
            for size in SIZES:
                times = {
                    "bubble_sort": [],
                    "merge_sort": [],
                }

                for repetition in range(REPEATS):
                    seed = SEED + repetition
                    numbers = generator(size, seed)
                    expected = sorted(numbers)

                    for name, algorithm in ALGORITHMS.items():
                        data = numbers.copy()

                        start = perf_counter()
                        result = algorithm(data)
                        end = perf_counter()

                        elapsed_ms = (end - start) * 1000

                        if result != expected:
                            raise AssertionError(f"{name} produced incorrect results")

                        times[name].append(elapsed_ms)

                        writer.writerow(
                            [
                                name,
                                data_type,
                                size,
                                repetition + 1,
                                seed,
                                elapsed_ms,
                            ]
                        )

                bubble_mean = mean(times["bubble_sort"])
                merge_mean = mean(times["merge_sort"])

                print(
                    f"{data_type:16} | "
                    f"size={size:5} | "
                    f"Bubble={bubble_mean:.3f} ms | "
                    f"Merge={merge_mean:.3f} ms"
                )

    print(f"\nResults saved to {output_path}")


if __name__ == "__main__":
    run_benchmark()
