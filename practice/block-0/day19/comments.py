import httpx

url = "https://jsonplaceholder.typicode.com/comments"
a = httpx.get(url, params={"postId": 2})
b = httpx.get(url, params={"postId": 1, "id": 3})
c = httpx.get(url, params={"postId": 9999})
d = httpx.get(url, params={"postId": 12, "id": 12})
print("A", a.status_code, len(a.json()))
print("B", b.status_code, len(b.json()))
print("C", c.status_code, len(c.json()))
print("D", d.status_code, len(d.json()))