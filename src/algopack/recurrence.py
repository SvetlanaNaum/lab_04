from algopack.exceptions import InvalidInputError, InvalidSizeError


def fibonacci_iterative(n):
    if not isinstance(n, int) or isinstance(n, bool):
        raise InvalidInputError('n должно быть целым числом')

    if n < 0:
        raise InvalidSizeError('n должно быть неотрицательным числом')

    if n == 0:
        return 0

    if n == 1:
        return 1

    a = 0
    b = 1

    for i in range(n - 1):
        c = a + b
        a = b
        b = c

    return b

def fibonacci_recursive(n):
    if not isinstance(n, int) or isinstance(n, bool):
        raise InvalidInputError('n должно быть целым числом')

    if n < 0:
        raise InvalidSizeError('n должно быть неотрицательным числом')

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)