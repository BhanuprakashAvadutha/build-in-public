import json
from pathlib import Path
import httpx

def get_users():
    url = "https://jsonplaceholder.typicode.com/users"
    file = Path(__file__).parent / "users.json"

    if file.exists():
        print("from file")
        with open(file, "r") as f:
            users = json.load(f)
    else:
        print("from server")
        users = httpx.get(url, timeout=5).json()
        with open(file, "w") as f:
            json.dump(users, f)

    return users

print(len(get_users()))
print(len(get_users()))


