import json
from pathlib import Path

here = Path(__file__).parent / "agent_runs.json"

if here.exists():
    with open(here, "r") as f:         # 1
        data = json.load(f)
else:
    data = {}

name = "scout"                         # 2
if name in data:
    data[name] = data[name] + 1
else:
    data[name] = 1

with open(here, "w") as f:             # 3
    json.dump(data, f)                 # 4

print(name, data[name])                # 5