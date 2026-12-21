import httpx

url = "https://jsonplaceholder.typicode.com/comments"

r = httpx.get(url, params={"post": 1})
print(r.url)
print(r.status_code, len(r.json()))