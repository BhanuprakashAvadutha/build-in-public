from cleaner2 import clean_rows
from cleaner2 import clean_all

def test_spaces_and_capitals():
    assert clean_rows([" SITA ", "delhi ", "300"]) == ["Sita", "Delhi", "300"]

def test_empty_city():
    assert clean_rows(["john", "", "250"]) == ["John", "Unknown", "250"]

def test_duplicate_only_once():
    rows = [
        ["name", "city", "amount"],
        ["ravi", "pune", "50"],
        [" RAVI ", "Pune", "50"],
    ]
    assert clean_all(rows) == [["Ravi", "Pune", "50"]]