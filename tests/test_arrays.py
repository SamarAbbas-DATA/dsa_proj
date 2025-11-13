from src.arrays import dynamic_array_append

def test_dynamic_array_append():
    arr = [1,2]
    assert dynamic_array_append(arr, 3) == [1,2,3]
