import pytest
from src.stack_queue import Stack, Queue

def test_stack_basic():
    s = Stack()
    s.push(1); s.push(2)
    assert s.peek() == 2
    assert s.pop() == 2
    assert s.pop() == 1
    with pytest.raises(IndexError):
        s.pop()

def test_queue_basic():
    q = Queue()
    q.enqueue(1); q.enqueue(2)
    assert q.dequeue() == 1
    assert q.dequeue() == 2
    with pytest.raises(IndexError):
        q.dequeue()
