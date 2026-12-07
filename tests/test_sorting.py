import pytest

from algopack.sorting import bubble_sort, merge_sort


@pytest.mark.parametrize('function', [
    bubble_sort,
    merge_sort,
])
@pytest.mark.parametrize(
    'data, expected',
    [
        ([5, 2, 8, 1, 3], [1, 2, 3, 5, 8]),
        ([], []),
        ([7], [7]),
        ([3, 1, 3, 2, 1], [1, 1, 2, 3, 3]),
        ([-5, 3, -1, 0], [-5, -1, 0, 3]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
    ]
)
def test_sorting(function, data, expected):
    assert function(data) == expected


@pytest.mark.parametrize('function', [
    bubble_sort,
    merge_sort,
])
def test_sorting_does_not_change_original(function):
    data = [5, 2, 8, 1]
    original = data.copy()

    function(data)

    assert data == original
