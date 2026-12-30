import json
from pathlib import Path
import httpx

file = Path(__file__).parent / "todos.json"
URL = "https://jsonplaceholder.typicode.com/todos"

def get_todos() -> list[dict]:
    if file.exists():
        print("from file")
        with open(file, "r") as f:
            data = json.load(f)
        
    else:
        print("from server")
        url = httpx.get(URL, timeout=10)
        data = url.json()
        with open(file, "w") as f:
            json.dump(data, f)
    return data


print(len(get_todos()))