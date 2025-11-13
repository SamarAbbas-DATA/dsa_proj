from collections import deque
from typing import Any

class Stack:
    def __init__(self):
        self._s = []
    def push(self, x: Any) -> None:
        self._s.append(x)
    def pop(self) -> Any:
        if not self._s:
            raise IndexError("pop from empty stack")
        return self._s.pop()
    def peek(self) -> Any:
        if not self._s:
            raise IndexError("peek from empty stack")
        return self._s[-1]
    def empty(self) -> bool:
        return not self._s

class Queue:
    def __init__(self):
        self._q = deque()
    def enqueue(self, x: Any) -> None:
        self._q.append(x)
    def dequeue(self) -> Any:
        if not self._q:
            raise IndexError("dequeue from empty queue")
        return self._q.popleft()
    def empty(self) -> bool:
        return not self._q
