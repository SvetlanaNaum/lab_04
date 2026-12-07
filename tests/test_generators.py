import pytest

from algopack.exceptions import InvalidInputError, InvalidSizeError
from algopack.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
)


def test_generate_random():
    result = generate_random(10, seed=42)

    assert len(result) == 10
    assert all(-100 <= x <= 100 for x in result)


def test_generate_random_reproducibility():
    assert generate_random(10, 42) == generate_random(10, 42)


def test_generate_sorted():
    assert generate_sorted(5) == [0, 1, 2, 3, 4]


def test_generate_reverse():
    assert generate_reverse(5) == [4, 3, 2, 1, 0]


def test_generate_nearly_sorted():
    result = generate_nearly_sorted(10, 42)

    assert sorted(result) == list(range(10))


def test_generate_nearly_sorted_reproducibility():
    assert generate_nearly_sorted(10, 42) == generate_nearly_sorted(10, 42)


def test_generate_duplicates():
    result = generate_duplicates(20, 42)

    assert len(result) == 20
    assert all(x in [0, 1, 2, 3, 4] for x in result)


def test_generate_duplicates_reproducibility():
    assert generate_duplicates(10, 42) == generate_duplicates(10, 42)


@pytest.mark.parametrize('function', [
    generate_random,
    generate_sorted,
    generate_reverse,
    generate_nearly_sorted,
    generate_duplicates,
])
def test_generators_zero_size(function):
    if function in (generate_random, generate_nearly_sorted, generate_duplicates):
        result = function(0, seed=42)
    else:
        result = function(0)

    assert result == []


@pytest.mark.parametrize('function', [
    generate_random,
    generate_sorted,
    generate_reverse,
    generate_nearly_sorted,
    generate_duplicates,
])
def test_generators_negative_size(function):
    with pytest.raises(InvalidSizeError):
        function(-1)


@pytest.mark.parametrize('function', [
    generate_random,
    generate_nearly_sorted,
    generate_duplicates,
])
def test_generators_invalid_seed(function):
    with pytest.raises(InvalidInputError):
        function(10, seed='42')
@pytest.mark.parametrize('function', [
    generate_random,
    generate_sorted,
    generate_reverse,
    generate_nearly_sorted,
    generate_duplicates,
])
def test_generators_invalid_size_type(function):
    with pytest.raises(InvalidSizeError):
        function('10')


@pytest.mark.parametrize('function', [
    generate_random,
    generate_sorted,
    generate_reverse,
    generate_nearly_sorted,
    generate_duplicates,
])
def test_generators_bool_size(function):
    with pytest.raises(InvalidSizeError):
        function(True)
