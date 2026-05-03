"""Compare merge sort, insertion sort, and Timsort using timeit."""

from dataclasses import dataclass
from random import Random
from statistics import mean
from timeit import Timer
from typing import Callable, Sequence, TypeVar

DATASET_SIZES = (2_000, 5_000, 10_000)
RANDOM_SEED = 42
TIMEIT_REPEAT = 5
TIMEIT_NUMBER = 1
NEARLY_SORTED_SWAP_RATIO = 0.05

T = TypeVar("T")


@dataclass(frozen=True)
class BenchmarkResult:
    """Store a benchmark measurement for one algorithm and dataset."""

    algorithm_name: str
    dataset_name: str
    dataset_size: int
    average_time_seconds: float


def merge_sort(values: Sequence[T]) -> list[T]:
    """Sort values using the merge sort algorithm."""

    if len(values) <= 1:

        return list(values)

    middle_index = len(values) // 2
    left_half = merge_sort(values[:middle_index])
    right_half = merge_sort(values[middle_index:])

    return merge(left_half, right_half)


def merge(left_half: Sequence[T], right_half: Sequence[T]) -> list[T]:
    """Merge two sorted sequences into a single sorted list."""

    merged_values: list[T] = []
    left_index = 0
    right_index = 0

    while left_index < len(left_half) and right_index < len(right_half):
        if left_half[left_index] <= right_half[right_index]:
            merged_values.append(left_half[left_index])
            left_index += 1
        else:
            merged_values.append(right_half[right_index])
            right_index += 1

    merged_values.extend(left_half[left_index:])
    merged_values.extend(right_half[right_index:])

    return merged_values


def insertion_sort(values: Sequence[T]) -> list[T]:
    """Sort values using insertion sort."""

    sorted_values = list(values)

    for index in range(1, len(sorted_values)):
        current_value = sorted_values[index]
        position = index - 1

        while position >= 0 and sorted_values[position] > current_value:
            sorted_values[position + 1] = sorted_values[position]
            position -= 1

        sorted_values[position + 1] = current_value

    return sorted_values


def timsort(values: Sequence[T]) -> list[T]:
    """Sort values using Python's built-in Timsort implementation."""

    return sorted(values)


def generate_random_data(size: int) -> list[int]:
    """Generate a deterministic random dataset."""

    random_generator = Random(RANDOM_SEED + size)

    return [random_generator.randint(0, size * 10) for _ in range(size)]


def generate_sorted_data(size: int) -> list[int]:
    """Generate an already sorted dataset."""

    return list(range(size))


def generate_reversed_data(size: int) -> list[int]:
    """Generate a reversed dataset."""

    return list(range(size, 0, -1))


def generate_nearly_sorted_data(size: int) -> list[int]:
    """Generate a dataset with a small number of shuffled elements."""

    values = list(range(size))
    random_generator = Random(RANDOM_SEED + size * 2)
    swap_count = max(1, int(size * NEARLY_SORTED_SWAP_RATIO))

    for _ in range(swap_count):
        first_index = random_generator.randrange(size)
        second_index = random_generator.randrange(size)
        values[first_index], values[second_index] = (
            values[second_index],
            values[first_index],
        )

    return values


def benchmark_sort(
    sort_function: Callable[[Sequence[int]], list[int]],
    dataset: Sequence[int],
) -> float:
    """Measure the average execution time of a sorting function."""

    timer = Timer(lambda: sort_function(dataset.copy()))
    measurements = timer.repeat(repeat=TIMEIT_REPEAT, number=TIMEIT_NUMBER)

    return mean(measurements) / TIMEIT_NUMBER


def build_benchmark_results() -> list[BenchmarkResult]:
    """Run benchmarks across all datasets and algorithms."""

    datasets: list[tuple[str, Callable[[int], list[int]]]] = [
        ("Random", generate_random_data),
        ("Sorted", generate_sorted_data),
        ("Reversed", generate_reversed_data),
        ("Nearly sorted", generate_nearly_sorted_data),
    ]
    algorithms: list[tuple[str, Callable[[Sequence[int]], list[int]]]] = [
        ("Merge sort", merge_sort),
        ("Insertion sort", insertion_sort),
        ("Timsort", timsort),
    ]

    benchmark_results: list[BenchmarkResult] = []

    for dataset_size in DATASET_SIZES:
        for dataset_name, dataset_factory in datasets:
            dataset = dataset_factory(dataset_size)
            for algorithm_name, algorithm in algorithms:
                # Print progress to see which measurement is running
                msg = (
                    f"Measuring {algorithm_name} on {dataset_name} "
                    f"(n={dataset_size})..."
                )
                print(msg)
                average_time_seconds = benchmark_sort(algorithm, dataset)
                finished_msg = (
                    f"Finished {algorithm_name} on {dataset_name} "
                    f"(n={dataset_size}): {average_time_seconds:.6f}s"
                )
                print(finished_msg)
                benchmark_results.append(
                    BenchmarkResult(
                        algorithm_name=algorithm_name,
                        dataset_name=dataset_name,
                        dataset_size=dataset_size,
                        average_time_seconds=average_time_seconds,
                    )
                )

    return benchmark_results


def print_results(results: Sequence[BenchmarkResult]) -> None:
    """Print benchmark results as a readable table."""

    header = f"{'Size':<10}{'Dataset':<15}{'Algorithm':<18}{'Average time (s)':<18}"
    print(header)
    print("-" * len(header))

    for result in results:
        print(
            f"{result.dataset_size:<10}{result.dataset_name:<15}"
            f"{result.algorithm_name:<18}{result.average_time_seconds:<18.8f}"
        )


def main() -> None:
    """Run the sorting benchmark and display the results."""

    results = build_benchmark_results()
    print_results(results)


if __name__ == "__main__":
    main()
