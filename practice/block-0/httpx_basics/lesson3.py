import httpx

r = httpx.get("https://jsonplaceholder.typicode.com/users")
users = r.json()
print(type(users))
print(len(users))
print(users[0]["name"])