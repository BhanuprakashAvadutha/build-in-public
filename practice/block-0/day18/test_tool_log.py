from tool_log import report

# Test name	Call	What should come back?

# test_slow	report("read", 4.5, True)	you decide
# test_exact_edge	report("search", 3, True)	you decide

def test_failed():
    assert report("email", 0.8, False) == "failed"

def test_slow():
    assert report("read", 4.5, True) == "slow"

def test_exact_edge():
    assert report("search", 3, True) == "success"

