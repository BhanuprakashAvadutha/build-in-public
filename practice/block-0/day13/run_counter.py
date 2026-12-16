# Address: where is runs.json? (build it from Path(__file__).parent)
# Load: if the file exists, load the dict. If not, start with {}
# Update: if "runs" is already in the dict, add 1. If not, set it to 1
# Save the dict, then print


import json
from pathlib import Path

here = Path(__file__).parent
file = here / "runs.json"

if file.exists():
    with open(file) as f:
        data = json.load(f)
else:
    data = {}

if "runs" in data:
    data["runs"] = data["runs"] + 1
else:
    data["runs"] = 1

with open(file, "w") as f:
    json.dump(data, f)

print("run number", data["runs"])