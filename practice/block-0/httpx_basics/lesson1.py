import httpx

r = httpx.get("https://jsonplaceholder.typicode.com/users/1")
print(r.status_code)

ra = httpx.get("https://jsonplaceholder.typicode.com/users/39")
print(ra.status_code)