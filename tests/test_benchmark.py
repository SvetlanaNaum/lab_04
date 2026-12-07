
import pytest

from algopack.benchmark import (
    benchmark_sort,
    run_benchmark,
    save_results_csv,
)
from algopack.exceptions import InvalidInputError, InvalidSizeError
from algopack.sorting import bubble_sort


def test_benchmark_sort():
    data = [5, 2, 8, 1, 3]

    result = benchmark_sort(bubble_sort, data, repeats=5)

    assert isinstance(result, float)
    assert result >= 0


def test_benchmark_sort_invalid_data():
    with pytest.raises(InvalidInputError):
        benchmark_sort(bubble_sort, 123)


def test_benchmark_sort_invalid_function():
    with pytest.raises(InvalidInputError):
        benchmark_sort(123, [1, 2, 3])


def test_benchmark_sort_invalid_repeats():
    with pytest.raises(InvalidSizeError):
        benchmark_sort(bubble_sort, [1, 2, 3], repeats=4)


def test_run_benchmark():
    results = run_benchmark([10], repeats=5)

    assert len(results) == 10

    for result in results:
        assert 'algorithm' in result
        assert 'data_type' in result
        assert 'size' in result
        assert 'average_time' in result


def test_run_benchmark_empty_sizes():
    with pytest.raises(InvalidSizeError):
        run_benchmark([])


def test_run_benchmark_invalid_sizes():
    with pytest.raises(InvalidInputError):
        run_benchmark('100')


def test_run_benchmark_negative_size():
    with pytest.raises(InvalidSizeError):
        run_benchmark([-10])


def test_run_benchmark_invalid_repeats():
    with pytest.raises(InvalidSizeError):
        run_benchmark([10], repeats=4)


def test_save_results_csv(tmp_path):
    results = run_benchmark([10], repeats=5)
    filename = tmp_path / 'reports' / 'benchmark.csv'

    save_results_csv(results, filename)

    assert filename.exists()

    content = filename.read_text(encoding='utf-8')

    assert 'algorithm,data_type,size,average_time' in content
    assert 'bubble_sort' in content
    assert 'merge_sort' in content


def test_save_results_csv_empty():
    with pytest.raises(InvalidSizeError):
        save_results_csv([])


def test_save_results_csv_invalid_data():
    with pytest.raises(InvalidInputError):
        save_results_csv('invalid')
