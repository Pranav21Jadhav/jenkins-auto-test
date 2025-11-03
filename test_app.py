# test_app.py
from app import add, subtract

def test_add():
    """Tests the add function"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_subtract():
    """Tests the subtract function"""
    assert subtract(10, 5) == 5
    assert subtract(2, 3) == -1