import csv
import time
from pathlib import Path

from algopack.exceptions import InvalidInputError, InvalidSizeError
from algopack.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
)
from algopack.sorting import bubble_sort, merge_sort


def benchmark_sort(sort_function, data: list[int], repeats: int = 5) -> float:
    if not isinstance(data, list):
        raise InvalidInputError('data должен быть списком')

    if not callable(sort_function):
        raise InvalidInputError('Невозможно вызвать функцию')

    if not isinstance(repeats, int) or isinstance(repeats, bool):
        raise InvalidSizeError('repeats должен быть положительным целым числом')

    if repeats < 5:
        raise InvalidSizeError(
            'repeats должен быть не меньше 5'
        )

    time_list = []

    for _ in range(repeats):
        data_copy = data.copy()

        start = time.perf_counter()

        sort_function(data_copy)

        end = time.perf_counter()

        elapsed = end - start
        time_list.append(elapsed)

    average_time = sum(time_list) / len(time_list)

    return average_time


def run_benchmark(
    sizes: list[int] | None = None,
    repeats: int = 5
) -> list[dict]:

    if sizes is None:
        sizes = [100, 1000, 10000]

    if not isinstance(sizes, list):
        raise InvalidInputError('sizes должен быть списком')

    if not sizes:
        raise InvalidSizeError('sizes не должен быть пустым')

    for size in sizes:
        if not isinstance(size, int) or isinstance(size, bool):
            raise InvalidSizeError('Размер должен быть целым числом')

        if size <= 0:
            raise InvalidSizeError('Размер должен быть положительным числом')

    if not isinstance(repeats, int) or isinstance(repeats, bool):
        raise InvalidSizeError('repeats должен быть целым числом')

    if repeats < 5:
        raise InvalidSizeError(
            'repeats должен быть не меньше 5'
        )

    results = []

    algorithms = [
        ('bubble_sort', bubble_sort),
        ('merge_sort', merge_sort),
    ]

    generators = [
        ('random', generate_random),
        ('sorted', generate_sorted),
        ('reverse', generate_reverse),
        ('nearly_sorted', generate_nearly_sorted),
        ('duplicates', generate_duplicates),
    ]

    for size in sizes:
        for data_type, generator in generators:

            if data_type in ('random', 'nearly_sorted', 'duplicates'):
                data = generator(size, seed=42)
            else:
                data = generator(size)

            for algorithm_name, sort_function in algorithms:
                average_time = benchmark_sort(
                    sort_function,
                    data,
                    repeats
                )

                result = {
                    'algorithm': algorithm_name,
                    'data_type': data_type,
                    'size': size,
                    'average_time': average_time,
                }

                results.append(result)

    return results


def save_results_csv(
    results: list[dict],
    filename: str = 'reports/benchmark.csv'
) -> None:

    if not isinstance(results, list):
        raise InvalidInputError('results должен быть списком')

    if not results:
        raise InvalidSizeError('results не должен быть пустым')

    if not isinstance(filename, (str, Path)) or not filename:
        raise InvalidInputError('filename должен быть непустым путём')

    fieldnames = [
        'algorithm',
        'data_type',
        'size',
        'average_time',
    ]

    for result in results:
        if not isinstance(result, dict):
            raise InvalidInputError('Каждый результат должен быть словарём')

        if not all(field in result for field in fieldnames):
            raise InvalidInputError('В словаре отсутствуют необходимые поля')

    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)
