import csv
from pathlib import Path

file = Path(__file__).parent / "messy.csv"

def read_rows(file: Path) -> list[list[str]]:
    with open(file, "r", newline="") as f:
        return list(csv.reader(f))
    
rows = read_rows(file)
print(rows[0])

for row in rows:
    print(row[0])