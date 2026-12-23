import httpx

url = "https://jsonplaceholder.typicode.com/posts"

all_posts = []
page = 1

# while True:
#     posts = httpx.get(url, params={"_page": page, "_limit": 10}).json()
#     if posts == []:
#         break
#     all_posts.extend(posts)
#     page = page + 1

# print(len(all_posts))
# print(page)

details = []
page = 1

while True:
    posts = httpx.get(url, params={"_page": page, "_limit": 9}).json()
    if posts == []:
        break
    details.extend(posts)
    page = page + 1
print()
print(len(details))