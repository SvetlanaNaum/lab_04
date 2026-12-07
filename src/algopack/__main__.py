from algopack.benchmark import run_benchmark, save_results_csv
from algopack.exceptions import AlgoPackError
from algopack.generators import (
    generate_duplicates,
    generate_nearly_sorted,
    generate_random,
    generate_reverse,
    generate_sorted,
)
from algopack.recurrence import fibonacci_iterative, fibonacci_recursive
from algopack.sorting import bubble_sort, merge_sort
from algopack.structures import Stack


def show_menu() -> None:
    print('\n========== ALGOPACK ==========')
    print('1. Числа Фибоначчи')
    print('2. Сортировка')
    print('3. Работа со стеком')
    print('4. Генерация данных')
    print('5. Сравнение алгоритмов')
    print('0. Выход')
    print('==============================')


def fibonacci_demo() -> None:
    n = int(input('Введите номер числа Фибоначчи: '))

    print('Итеративный метод:', fibonacci_iterative(n))
    print('Рекурсивный метод:', fibonacci_recursive(n))


def sorting_demo() -> None:
    data = list(map(int, input('Введите числа через пробел: ').split()))

    print('Исходный список:', data)
    print('Bubble Sort:', bubble_sort(data))
    print('Merge Sort:', merge_sort(data))


def stack_demo() -> None:
    stack = Stack()

    while True:
        print('\n--- Работа со стеком ---')
        print('1. Добавить элемент')
        print('2. Удалить верхний элемент')
        print('3. Посмотреть верхний элемент')
        print('4. Показать размер стека')
        print('0. Вернуться в главное меню')

        choice = input('Выберите действие: ')

        if choice == '1':
            value = input('Введите значение: ')
            stack.push(value)
            print('Элемент добавлен')

        elif choice == '2':
            print('Удалённый элемент:', stack.pop())

        elif choice == '3':
            print('Верхний элемент:', stack.peek())

        elif choice == '4':
            print('Размер стека:', len(stack))

        elif choice == '0':
            break

        else:
            print('Неизвестная команда')


def generators_demo() -> None:
    size = int(input('Введите размер списка: '))

    generators = {
        '1': ('Случайный', generate_random),
        '2': ('Отсортированный', generate_sorted),
        '3': ('Обратный', generate_reverse),
        '4': ('Почти отсортированный', generate_nearly_sorted),
        '5': ('С повторениями', generate_duplicates),
    }

    print('\nВыберите тип данных:')
    for key, (name, _) in generators.items():
        print(f'{key}. {name}')

    choice = input('Ваш выбор: ')

    if choice not in generators:
        print('Неизвестная команда')
        return

    name, generator = generators[choice]

    if choice in ('1', '4', '5'):
        data = generator(size, seed=42)
    else:
        data = generator(size)

    print(f'{name}:', data)


def benchmark_demo() -> None:
    sizes_input = input(
        'Введите размеры через пробел (Enter — стандартные 100, 1000, 10000): '
    )

    if sizes_input.strip():
        sizes = list(map(int, sizes_input.split()))
    else:
        sizes = None

    repeats_input = input('Введите количество повторений (Enter — 5): ')
    repeats = int(repeats_input) if repeats_input.strip() else 5

    results = run_benchmark(sizes, repeats)

    filename = 'reports/benchmark.csv'
    save_results_csv(results, filename)

    print(f'Измерения завершены. Получено результатов: {len(results)}')
    print(f'Отчёт сохранён: {filename}')


def main() -> None:
    while True:
        show_menu()
        choice = input('Выберите пункт меню: ')

        try:
            if choice == '1':
                fibonacci_demo()

            elif choice == '2':
                sorting_demo()

            elif choice == '3':
                stack_demo()

            elif choice == '4':
                generators_demo()

            elif choice == '5':
                benchmark_demo()

            elif choice == '0':
                print('Завершение программы.')
                break

            else:
                print('Неизвестная команда. Попробуйте ещё раз.')

        except (ValueError, AlgoPackError) as error:
            print(f'Ошибка: {error}')


if __name__ == '__main__':
    main()
