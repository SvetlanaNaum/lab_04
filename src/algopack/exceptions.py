class AlgoPackError(Exception):
    """Базовая ошибка пакета."""

class InvalidInputError(AlgoPackError):
    """Некорректные входные данные."""

class InvalidSizeError(AlgoPackError):
    """Недопустимый размер данных."""

class EmptyStructureError(AlgoPackError):
    """Попытка получить элемент из пустой структуры."""