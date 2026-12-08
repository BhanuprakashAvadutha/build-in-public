import json
from pathlib import Path

here = Path(__file__).parent
box = here / "box.json"
data = {"a": 1, "b": 2}

with open(box, "w") as f:
    json.dump(data, f)

with open(box, "r") as f:
    back = json.load(f)

print("back")
print(len(back))
print(back["b"])
print(box.name)