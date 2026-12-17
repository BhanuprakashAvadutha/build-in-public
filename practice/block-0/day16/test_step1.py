def crm(sell: str):
    return sell + 15


def small():
    assert crm(15) == 30
    

def mediaum():
    assert crm(30) == 45


def big():
    assert crm(75) == 90
