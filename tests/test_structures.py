import pytest

from algopack.exceptions import EmptyStructureError
from algopack.structures import Stack


def test_stack_push():
    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert len(stack) == 2


def test_stack_pop():
    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert stack.pop() == 20
    assert stack.pop() == 10


def test_stack_peek():
    stack = Stack()

    stack.push(10)
    stack.push(20)

    assert stack.peek() == 20
    assert len(stack) == 2


def test_stack_empty_pop():
    stack = Stack()

    with pytest.raises(EmptyStructureError):
        stack.pop()


def test_stack_empty_peek():
    stack = Stack()

    with pytest.raises(EmptyStructureError):
        stack.peek()


def test_stack_bool():
    stack = Stack()

    assert not stack

    stack.push(10)

    assert stack
