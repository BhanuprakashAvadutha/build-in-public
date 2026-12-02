import json
from pathlib import Path

def load_memory(path):
    if Path(path).exists():
        with open(path, "r") as f:
            return json.load(f)
    else:
        return {}

def save_memory(path, data):
    with open(path, "w") as f:
        json.dump(data, f)
