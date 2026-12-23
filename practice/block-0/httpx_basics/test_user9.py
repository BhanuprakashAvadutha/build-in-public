from user_tool import get_email

def test_first_user():
    assert get_email(1) == "Sincere@april.biz"

def test_unknown_user():
    assert get_email(99) == "not found"


def test_last_user():
    assert get_email(10) == "Rey.Padberg@karina.biz"
