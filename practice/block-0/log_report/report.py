import re
from collections import Counter, defaultdict
from pathlib import Path

file = Path(__file__).parent / "agent.txt"

def read_lines(file: Path) -> list[str]:
    with open(file, "r") as f:
        text = f.read()
    return text.split("\n")

def count_errors(lines: list[str]) -> dict[str, int]:
    tools = []
    for line in lines:
        m = re.search(r"ERROR (\w+) took", line)
        if m is not None:
            tools.append(m.group(1))
    return Counter(tools)

def group_times(lines: list[str]) -> dict[str, list[int]]:
    groups = defaultdict(list)
    for line in lines:
        m = re.search(r"(\w+) took (\d+) ms", line)
        if m is not None:
            tool = m.group(1)
            ms = int(m.group(2))
            groups[tool].append(ms)
    return groups

lines = read_lines(file)
print(count_errors(lines))

times = group_times(lines)
print(times["search"])
print(times["payment"])
print(times["email"])