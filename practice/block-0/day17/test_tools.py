# Test	Situation
# test_some_failed	3 calls, 2 of them failed
# test_all_ok	Every call worked
# test_empty	An empty list

# Work out each right side by hand before you run anything. A quick reminder: ToolCall("email", 2.0, False) failed,
# while ToolCall("search", 1.5) worked, because ok defaults to True.
from tools import ToolCall, failed_tools

def test_some_failed():
    names = [ToolCall("bhanu", 1.23, False), ToolCall("shiva", 1.3), ToolCall("karthi", 4.23)]
    assert failed_tools(names) == ["bhanu"]

def test_all_failed():
    names = [ToolCall("bhanu", 1.23, False), ToolCall("shiva", 6.23, False), ToolCall("bhavana", 12.23, False)]
    assert failed_tools(names) == ["bhanu", "shiva", "bhavana"]


def test_empty_list():
    names = []
    assert failed_tools(names) == []