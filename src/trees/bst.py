from typing import Any, Optional

class BSTNode:
    __slots__=("key","left","right")
    def __init__(self, key: Any):
        self.key = key
        self.left: Optional["BSTNode"] = None
        self.right: Optional["BSTNode"] = None

class BST:
    def __init__(self):
        self.root: Optional[BSTNode] = None
    def insert(self, key: Any) -> None:
        def _ins(node: Optional[BSTNode], k: Any) -> BSTNode:
            if not node:
                return BSTNode(k)
            if k < node.key:
                node.left = _ins(node.left, k)
            elif k > node.key:
                node.right = _ins(node.right, k)
            return node
        self.root = _ins(self.root, key)
    def search(self, key: Any) -> bool:
        cur = self.root
        while cur:
            if key == cur.key:
                return True
            cur = cur.left if key < cur.key else cur.right
        return False
