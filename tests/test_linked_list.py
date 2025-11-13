import pytest
from src.linked_list import SinglyLinkedList

def test_sll_push_pop_find():
    ll = SinglyLinkedList()
    ll.push_front(3); ll.push_front(2); ll.push_front(1)
    assert ll.find(2) is True
    assert ll.to_list() == [1,2,3]
    assert ll.pop_front() == 1
    assert ll.to_list() == [2,3]
    with pytest.raises(IndexError):
        empty = SinglyLinkedList(); empty.pop_front()
