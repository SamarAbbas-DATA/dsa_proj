from src.trees.bst import BST
from src.trees.avl import AVL

def test_bst_search_insert():
    bst = BST()
    for x in [5,2,8,1,3]:
        bst.insert(x)
    assert bst.search(3)
    assert not bst.search(7)

def test_avl_balances_and_search():
    avl = AVL()
    for x in [10,20,30,40,50,25]:
        avl.insert(x)
    assert avl.search(25)
    assert not avl.search(99)
