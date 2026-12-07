import random

from algopack.exceptions import InvalidInputError, InvalidSizeError


def generate_random(size: int, seed: int | None = None) -> list[int]:
    if not isinstance(size, int) or isinstance(size, bool):
        raise InvalidSizeError('size должен быть целым значением')

    if size < 0:
        raise InvalidSizeError('size должен быть неотрицательным')

    if seed is not None and (
            not isinstance(seed, int) or isinstance(seed, bool)
    ):
        raise InvalidInputError('seed должен быть целым числом')


    rng = random.Random(seed)

    result = []

    for i in range(size):
        result.append(rng.randint(-100, 100))

    return result

def generate_sorted(size: int) -> list[int]:
    if not isinstance(size, int) or isinstance(size, bool):
        raise InvalidSizeError('size должен быть целым числом')

    if size < 0:
        raise InvalidSizeError('size должен быть неотрицательным')

    result = list(range(size))

    return result

def generate_reverse(size: int) -> list[int]:
    if not isinstance(size, int) or isinstance(size, bool):
        raise InvalidSizeError('size должен быть целым числом')

    if size < 0:
        raise InvalidSizeError('size должен быть неотрицательным')

    result = list(reversed(range(size)))

    return result

def generate_nearly_sorted(size: int, seed: int | None = None) -> list[int]:
    if not isinstance(size, int) or isinstance(size, bool):
        raise InvalidSizeError('size должен быть целым значением')

    if size < 0:
        raise InvalidSizeError('size должен быть неотрицательным')

    if seed is not None and (
            not isinstance(seed, int) or isinstance(seed, bool)
    ):
        raise InvalidInputError('seed должен быть целым числом')

    rng = random.Random(seed)

    numbers = list(range(size))
    result = numbers.copy()

    if len(result) > 1:
        count_sort = max(1, size // 10)

        for _ in range(count_sort):
            index1 = rng.randrange(size)
            index2 = rng.randrange(size)

            result[index1], result[index2] = result[index2], result[index1]

    return result

def generate_duplicates(size: int, seed: int | None = None) -> list[int]:
    if not isinstance(size, int) or isinstance(size, bool):
        raise InvalidSizeError('size должен быть целым значением')

    if size < 0:
        raise InvalidSizeError('size должен быть неотрицательным')

    if seed is not None and (
            not isinstance(seed, int) or isinstance(seed, bool)
    ):
        raise InvalidInputError('seed должен быть целым числом')

    rng = random.Random(seed)

    values = [0, 1, 2, 3, 4]

    result = []

    for _ in range(size):
        result.append(rng.choice(values))

    return result
