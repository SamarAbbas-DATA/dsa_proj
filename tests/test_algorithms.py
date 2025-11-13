import random
from algorithms.sorting import bubble_sort, insertion_sort, merge_sort
from algorithms.searching import linear_search, binary_search

def test_sorting_correctness():
    for _ in range(50):
        arr = [random.randint(-100,100) for _ in range(random.randint(0,60))]
        expected = sorted(arr)
        assert bubble_sort(arr) == expected
        assert insertion_sort(arr) == expected
        assert merge_sort(arr) == expected

def test_binary_search_found_and_not_found():
    arr = sorted([1,2,2,3,5,8,13,21])
    assert binary_search(arr, 5) != -1
    assert binary_search(arr, 4) == -1

def test_linear_search_edgecases():
    assert linear_search([], 1) == -1
    assert linear_search([42], 42) == 0
