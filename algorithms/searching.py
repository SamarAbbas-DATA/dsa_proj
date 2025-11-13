from typing import List, Any

def linear_search(a: List[Any], target: Any) -> int:
    for i, x in enumerate(a):
        if x == target:
            return i
    return -1

def binary_search(a: List[int], target: int) -> int:
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
