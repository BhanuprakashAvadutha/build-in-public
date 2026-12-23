import httpx

# a = 1

# while a >= 10:
#     bro = []
#     r = httpx.get("https://jsonplaceholder.typicode.com/users/a")
#     user = r.json()
#     bro.append(user["name"])
#     print(type(user))
#     print(user["name"])
#     print(bro)


r = httpx.get("https://jsonplaceholder.typicode.com/users/2")
user = r.json()
print(type(user))
print(user["phone"])