import pytest

from algopack.exceptions import InvalidInputError, InvalidSizeError
from algopack.recurrence import fibonacci_iterative, fibonacci_recursive


@pytest.mark.parametrize(
    'n, expected',
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (5, 5),
        (10, 55),
        (15, 610),
    ]
)
def test_fibonacci_iterative(n, expected):
    assert fibonacci_iterative(n) == expected


@pytest.mark.parametrize(
    'n, expected',
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (5, 5),
        (10, 55),
        (15, 610),
    ]
)
def test_fibonacci_recursive(n, expected):
    assert fibonacci_recursive(n) == expected


@pytest.mark.parametrize('function', [
    fibonacci_iterative,
    fibonacci_recursive,
])
def test_fibonacci_invalid_type(function):
    with pytest.raises(InvalidInputError):
        function('10')


@pytest.mark.parametrize('function', [
    fibonacci_iterative,
    fibonacci_recursive,
])
def test_fibonacci_negative(function):
    with pytest.raises(InvalidSizeError):
        function(-5)


@pytest.mark.parametrize('function', [
    fibonacci_iterative,
    fibonacci_recursive,
])
def test_fibonacci_bool(function):
    with pytest.raises(InvalidInputError):
        function(True)
