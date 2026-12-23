import httpx

r = httpx.get("https://jsonplaceholder.typicode.com/users")
users = r.json()


for i in range(9):
    names = []
    for user in users:
        names.append(user["name"])
print(names)
