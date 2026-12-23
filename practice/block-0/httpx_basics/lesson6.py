import httpx

url = "https://jsonplaceholder.typicode.com/todos"

r = httpx.get(url)
print(len(r.json()))

r = httpx.get(url, params={"userId": 1})
print(len(r.json()))
print(r.url)