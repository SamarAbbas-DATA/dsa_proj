from typing import Any, List, Optional, Tuple

class ChainedHashTable:
    def __init__(self, capacity: int = 8):
        self._buckets: List[List[Tuple[Any,Any]]] = [[] for _ in range(capacity)]
        self._n = 0
    def _hash(self, key: Any) -> int:
        return hash(key) % len(self._buckets)
    def put(self, key: Any, value: Any) -> None:
        b = self._buckets[self._hash(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                b[i] = (key, value)
                return
        b.append((key, value))
        self._n += 1
        if self._n / len(self._buckets) > 0.75:
            self._resize(len(self._buckets) * 2)
    def get(self, key: Any) -> Optional[Any]:
        for k, v in self._buckets[self._hash(key)]:
            if k == key:
                return v
        return None
    def _resize(self, newcap: int) -> None:
        old = self._buckets
        self._buckets = [[] for _ in range(newcap)]
        self._n = 0
        for bucket in old:
            for k, v in bucket:
                self.put(k, v)
