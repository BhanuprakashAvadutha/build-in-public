import httpx

r = httpx.get("https://jsonplaceholder.typicode.com/users/1")
print(r.text)
print(type(r.text))

r2 = httpx.get("https://jsonplaceholder.typicode.com/users/2")
print(r2.text["website"])

