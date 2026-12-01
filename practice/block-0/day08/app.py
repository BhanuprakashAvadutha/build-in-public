import csv
from report_tools import RowError, check_row, log

counts = {}

calls = [
    {"tool": "search", "ms": "120"},
    {"tool": "calc",   "ms": "oops"},
    {"tool": "search", "ms": "95"},
    {"tool": "email",  "ms": "200"},
    {"tool": "calc",   "ms": "40"},
]

with open("calls.csv", "r") as f:
    for row in csv.reader(f):
        if row[0] == "tool":
            continue
        try:
            name = check_row(row)
            if name in counts:
                counts[name] = counts[name] + 1
            else:
                counts[name] = 1
        except RowError as e:
            log("skipped: " + str(e))
print(counts)