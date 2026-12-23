import httpx

url = "https://httpbin.org/bearer"

r = httpx.get(url)
print(r.status_code)


r = httpx.get(url, headers={"Authorization": "Bearer my-key"})
print(r.status_code)
print(r.url)