def crm(sell: int) -> int:
    return sell + 15

def test_small():
    assert crm(15) == 30

def test_medium():
    assert crm(30) == 45

def test_big():
    assert crm(75) == 90