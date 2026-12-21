import httpx

url = "https://jsonplaceholder.typicode.com/comments"

r = httpx.get(url, params={"postId": 1})
comments = r.json()
print(comments[3]["email"])