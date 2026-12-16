# In a new file, again3.py, write it from memory with two changes: 
# the file is tool_runs.json and the name is "search".
# Run it twice; you should get search 1, then search 2.

import json
from pathlib import Path

here = Path(__file__).parent / "tool.json"

if here.exists():
    with open(here, "r") as f:
        data = json.load(f)
else:
    data = {}

name = "search"
if name in data:
    data[name] = data[name] + 1
else:
    data[name] = 1

with open(here, "w") as f:
    json.dump(data, f)

print(name, data[name])
