import pytest

from algopack import __main__ as app


def test_show_menu(capsys):
    app.show_menu()

    output = capsys.readouterr().out

    assert 'ALGOPACK' in output
    assert 'Числа Фибоначчи' in output
    assert 'Сравнение алгоритмов' in output


def test_fibonacci_demo(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda _: '5')

    app.fibonacci_demo()

    output = capsys.readouterr().out

    assert '5' in output


def test_sorting_demo(monkeypatch, capsys):
    monkeypatch.setattr('builtins.input', lambda _: '5 2 8 1 3')

    app.sorting_demo()

    output = capsys.readouterr().out

    assert 'Исходный список' in output
    assert '[1, 2, 3, 5, 8]' in output


def test_stack_demo(monkeypatch, capsys):
    inputs = iter([
        '1', 'first',
        '1', 'second',
        '3',
        '4',
        '2',
        '0',
    ])

    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    app.stack_demo()

    output = capsys.readouterr().out

    assert 'Элемент добавлен' in output
    assert 'second' in output
    assert 'Размер стека: 2' in output
    assert 'Удалённый элемент: second' in output


@pytest.mark.parametrize('choice', ['1', '2', '3', '4', '5'])
def test_generators_demo(monkeypatch, capsys, choice):
    inputs = iter(['5', choice])

    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    app.generators_demo()

    output = capsys.readouterr().out

    assert len(output) > 0


def test_generators_demo_invalid_choice(monkeypatch, capsys):
    inputs = iter(['5', '9'])

    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    app.generators_demo()

    assert 'Неизвестная команда' in capsys.readouterr().out


def test_benchmark_demo(monkeypatch, capsys):
    inputs = iter(['10 20', '3'])

    monkeypatch.setattr(
        'builtins.input',
        lambda _: next(inputs)
    )

    monkeypatch.setattr(
        app,
        'run_benchmark',
        lambda sizes, repeats: [{'algorithm': 'test'}]
    )

    monkeypatch.setattr(
        app,
        'save_results_csv',
        lambda results, filename: None
    )

    app.benchmark_demo()

    output = capsys.readouterr().out

    assert 'Измерения завершены' in output
    assert 'Получено результатов: 1' in output

def test_benchmark_demo_default_values(monkeypatch, capsys):
    inputs = iter(['', ''])

    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    def fake_benchmark(sizes, repeats):
        assert sizes is None
        assert repeats == 5
        return [{'algorithm': 'test'}]

    monkeypatch.setattr(app, 'run_benchmark', fake_benchmark)
    monkeypatch.setattr(app, 'save_results_csv', lambda results, filename: None)

    app.benchmark_demo()

    assert 'Измерения завершены' in capsys.readouterr().out


def test_main_menu_commands(monkeypatch, capsys):
    inputs = iter(['1', '2', '3', '4', '5', '9', '0'])

    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    monkeypatch.setattr(app, 'fibonacci_demo', lambda: None)
    monkeypatch.setattr(app, 'sorting_demo', lambda: None)
    monkeypatch.setattr(app, 'stack_demo', lambda: None)
    monkeypatch.setattr(app, 'generators_demo', lambda: None)
    monkeypatch.setattr(app, 'benchmark_demo', lambda: None)

    app.main()

    output = capsys.readouterr().out

    assert 'Неизвестная команда' in output
    assert 'Завершение программы' in output


def test_main_handles_value_error(monkeypatch, capsys):
    inputs = iter(['1', '0'])

    monkeypatch.setattr('builtins.input', lambda _: next(inputs))

    def raise_error():
        raise ValueError('Тестовая ошибка')

    monkeypatch.setattr(app, 'fibonacci_demo', raise_error)

    app.main()

    output = capsys.readouterr().out

    assert 'Ошибка: Тестовая ошибка' in output