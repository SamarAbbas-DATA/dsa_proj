from typing import Any, Optional, Callable

class BTNode:
    __slots__=("val","left","right")
    def __init__(self, val: Any):
        self.val = val
        self.left: Optional["BTNode"] = None
        self.right: Optional["BTNode"] = None

def preorder(root: Optional[BTNode], visit: Callable[[Any], None]) -> None:
    if not root:
        return
    visit(root.val)
    preorder(root.left, visit)
    preorder(root.right, visit)

def inorder(root: Optional[BTNode], visit: Callable[[Any], None]) -> None:
    if not root:
        return
    inorder(root.left, visit)
    visit(root.val)
    inorder(root.right, visit)

def postorder(root: Optional[BTNode], visit: Callable[[Any], None]) -> None:
    if not root:
        return
    postorder(root.left, visit)
    postorder(root.right, visit)
    visit(root.val)
