import httpx

r = httpx.get("https://jsonplaceholder.typicode.com/users")
users = r.json()
print(len(users))
print(users[2]["email"])
print(users[-1]["address"]["city"])


# how many users there are
# the email of the third user
# the city of the last user