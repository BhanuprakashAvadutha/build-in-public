import httpx
from pathlib import Path
import json

def get_todos():
    url = "https://jsonplaceholder.typicode.com/todos"
    memory = Path(__file__).parent / "todos.json"

    if memory.exists():
        print("from file")
        with open(memory, "r") as f:
            todos = json.load(f)
    else:
        print("from server")
        todos = httpx.get(url).json()
        with open(memory, "w") as f:
            json.dump(todos, f)

    return todos

print(len(get_todos()))
print(len(get_todos()))
