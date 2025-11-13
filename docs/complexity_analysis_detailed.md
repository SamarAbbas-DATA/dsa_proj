# Complexity Analysis (Detailed)

See README for project overview. This document provides time/space complexity details, and connects theory to the empirical results in the notebook.

## Linear Structures
- Dynamic array: amortized O(1) append; O(1) index; O(n) insert/delete.
- Singly linked list: O(1) push/pop front; O(n) find.
- Stack/Queue: O(1) operations; O(n) space.

## Trees
- Traversals (pre/in/post): O(n) time, O(h) stack space.
- BST: avg O(log n), worst O(n); space O(n).
- AVL: search/insert O(log n); rotations O(1); space O(n) + height metadata.

## Hash Table (Chaining)
- Average get/put ≈ O(1) with bounded load factor (α ≤ 0.75).
- Worst case O(n) when all collide; space O(n + m).

## Searching & Sorting
- Linear search O(n); Binary search O(log n) on sorted arrays.
- Bubble: best O(n), avg/worst O(n²), stable, O(1) space.
- Insertion: best O(n), avg/worst O(n²), stable, O(1) space.
- Merge: O(n log n), stable, O(n) extra space.

## Practical Guidance
- Large arrays: Merge (or Python's Timsort).
- Nearly-sorted tiny arrays: Insertion.
- Ordered set/map: AVL.
- Key-value store: hash table with capped load factor.
