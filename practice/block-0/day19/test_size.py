# 2. Create test_size.py with 3 tests:

# Test	Tokens
# test_small	200
# test_big	5000
# test_exact	exactly 1000
from size import size_check

def test_small():
    assert size_check(200) == "ok"

def test_big():
    assert size_check(5000) == "too long"

def test_exact():
    assert size_check(1000)== "ok"