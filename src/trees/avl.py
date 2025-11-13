from typing import Optional, Any

class AVLNode:
    __slots__=("key","left","right","h")
    def __init__(self, key: Any):
        self.key = key
        self.left: Optional["AVLNode"] = None
        self.right: Optional["AVLNode"] = None
        self.h = 1

def height(n: Optional["AVLNode"]) -> int:
    return n.h if n else 0

def update(n: "AVLNode") -> None:
    n.h = max(height(n.left), height(n.right)) + 1

def balance_factor(n: "AVLNode") -> int:
    return height(n.left) - height(n.right)

def rotate_right(y: "AVLNode") -> "AVLNode":
    x = y.left
    T2 = x.right
    x.right = y
    y.left = T2
    update(y); update(x)
    return x

def rotate_left(x: "AVLNode") -> "AVLNode":
    y = x.right
    T2 = y.left
    y.left = x
    x.right = T2
    update(x); update(y)
    return y

def rebalance(n: "AVLNode") -> "AVLNode":
    bf = balance_factor(n)
    if bf > 1:
        if balance_factor(n.left) < 0:
            n.left = rotate_left(n.left)
        return rotate_right(n)
    if bf < -1:
        if balance_factor(n.right) > 0:
            n.right = rotate_right(n.right)
        return rotate_left(n)
    return n

class AVL:
    def __init__(self):
        self.root: Optional[AVLNode] = None
    def insert(self, key: Any) -> None:
        def _ins(node: Optional[AVLNode], k: Any) -> AVLNode:
            if not node:
                return AVLNode(k)
            if k < node.key:
                node.left = _ins(node.left, k)
            elif k > node.key:
                node.right = _ins(node.right, k)
            update(node)
            return rebalance(node)
        self.root = _ins(self.root, key)
    def search(self, key: Any) -> bool:
        cur = self.root
        while cur:
            if key == cur.key:
                return True
            cur = cur.left if key < cur.key else cur.right
        return False
