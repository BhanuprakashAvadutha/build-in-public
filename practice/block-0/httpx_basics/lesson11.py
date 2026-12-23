# import json
# from pathlib import Path
# import httpx

# file = Path(__file__).parent / "users.json"
url = "https://jsonplaceholder.typicode.com/users"
# if file.exists():
#     print("from file")
#     with open(file, "r") as f:
#         users = json.load(f)
# else:
#     print("from server")
#     users = httpx.get(url).json()
#     with open(file, "w") as f:
#         json.dump(users, f)

# print(len(users))


import json
from pathlib import Path
import httpx

file = Path(__file__).parent / "user.json"

if file.exists():
    print("from the file")
    URL = httpx.get(url).json()
    with open(file, "r") as f:
        users = json.load(f)
else:
    print("from server")
    users = httpx.get(url).json()
    with open(file, "w") as f:
        json.dump(users, f)
print(users)


print(len(get_todos()))
print(len(get_todos()))