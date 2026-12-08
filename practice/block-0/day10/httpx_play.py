import httpx

r = httpx.get("https://httpbin.org/uuid")
data = r.json()
print(data)
print(data["uuid"])