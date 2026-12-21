from albums import get_titles

# rule: user 1 has 10 albums
def test_count():
    assert len(get_titles(1)) == 10

# rule: the first title for user 1 is "quidem molestiae enim"
def test_first_title():
    assert get_titles(1)[0] == "quidem molestiae enim"

# rule: user 9999 does not exist, so there are no titles
def test_unknown_user():
    assert get_titles(9999) == []