import csv
rows = [["tool", "ms"],
        ["Search ", "120"],
        ["", "50"],
        ["calc", "oops"],
        [" SEARCH", "95"],
        ["email", "200"]]
with open("calls.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
print("calls.csv created")