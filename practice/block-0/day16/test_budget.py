# Import your function, the same way test_Review.py does
# Write 3 tests:

from budget import cheap_calls

def test_thecase():
    bro = [23, 12, 1 , 43, 42, 5]
    assert cheap_calls(bro, 14) == [12, 1, 5]


def test_zero():
    bro = [23, 12, 1 , 43, 42, 5]
    assert cheap_calls(bro, 0) == []

def test_max():
    bro = [23, 12, 1 , 43, 42, 5]
    assert cheap_calls(bro, 100) == [23, 12, 1 , 43, 42, 5]

def test_max_cost():
    bro = [23, 12, 1 , 43, 42, 5]
    assert cheap_calls(bro, 42) == [23, 12, 1, 42, 5]