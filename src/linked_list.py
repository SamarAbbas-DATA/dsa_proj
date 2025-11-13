from typing import Any, Optional

class ListNode:
    __slots__ = ("val","next")
    def __init__(self, val: Any, next: Optional["ListNode"]=None):
        self.val = val
        self.next = next

class SinglyLinkedList:
    def __init__(self):
        self.head: Optional[ListNode] = None

    def push_front(self, val: Any) -> None:
        self.head = ListNode(val, self.head)

    def pop_front(self) -> Any:
        if not self.head:
            raise IndexError("pop from empty list")
        val = self.head.val
        self.head = self.head.next
        return val

    def find(self, target: Any) -> bool:
        cur = self.head
        while cur:
            if cur.val == target:
                return True
            cur = cur.next
        return False

    def to_list(self) -> list:
        out = []
        cur = self.head
        while cur:
            out.append(cur.val)
            cur = cur.next
        return out
