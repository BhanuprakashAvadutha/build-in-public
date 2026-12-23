

# the name
# the email
# the city
import httpx
dat = {}
r = httpx.get("https://jsonplaceholder.typicode.com/users/2")
data = r.json()
print(f" name: {data["name"]}")
print(f"email: {data["email"]}")
print(f"city: {data["address"]["city"]}")
# Careful with the city: it's not directly in user. It's inside another dict called address:

# "address": {
#     "street": "Victor Plains",
#     "city": "Wisokyburgh"
# }