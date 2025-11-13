# Design & Usage

This project implements core data structures (arrays, linked lists, stacks, queues, binary trees, BST, AVL) and algorithms (sorting, searching), plus a basic hash table.

## Structure
- `src/` — data structures (pure Python modules)
- `algorithms/` — sorting/searching
- `tests/` — `pytest` unit tests
- `notebooks/` — performance analysis and validation
- `docs/` — documentation
- `slides/` — presentation outline

## Usage Examples

### Stack & Queue
```python
from src.stack_queue import Stack, Queue
s = Stack(); s.push(1); s.push(2); s.pop()
q = Queue(); q.enqueue("a"); q.enqueue("b"); q.dequeue()
```

### BST & AVL
```python
from src.trees.bst import BST
from src.trees.avl import AVL
bst = BST(); [bst.insert(x) for x in [5,2,8,1,3]]
bst.search(3)
avl = AVL(); [avl.insert(x) for x in [10,20,30,40,50,25]]
avl.search(25)
```

### Hash Table
```python
from src.hashtable import ChainedHashTable
ht = ChainedHashTable()
ht.put("apple", 1); ht.put("banana", 2)
assert ht.get("apple") == 1
```
