import csv
from pathlib import Path

file = Path(__file__).parent / "messy.csv"

def read_rows(file: Path) ->list[list[str]]:
    with open(file, "r", newline="") as f:
        return list(csv.reader(f))


# print(read_rows(file))

def clean_rows(row: list[str]) -> list[str]:
    name = row[0].strip().title()
    city = row[1].strip().title()
    amount = row[2].strip()
    if city == "":
        city = "Unknown"
    return [name, city, amount]

# row = read_rows(file)
# for ro in row:
#     print(clean_rows(ro))

def clean_all(rows: list[list[str]]) -> list[list[str]]:
    results = []
    for row in rows[1:]:
        clean = clean_rows(row)
        if not clean[2].isdigit():
            print("rejected:", clean)
            continue
        if clean not in results:
            results.append(clean)
    return results

def save_rows(rows: list[list[str]], file: Path) -> None:
    with open(file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "city", "amount"])
        writer.writerows(rows)

clean_file = Path(__file__).parent / "clean.csv"

if __name__ == "__main__":
    rows = read_rows(file)
    save_rows(clean_all(rows), clean_file)
    print("saved")



