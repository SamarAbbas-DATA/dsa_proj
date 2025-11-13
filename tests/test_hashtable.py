from src.hashtable import ChainedHashTable

def test_put_get_and_resize():
    ht = ChainedHashTable(2)
    for i in range(50):
        ht.put(f"k{i}", i)
    for i in range(50):
        assert ht.get(f"k{i}") == i
    assert ht.get("missing") is None
