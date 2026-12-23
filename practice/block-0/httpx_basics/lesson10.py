import httpx

url = "https://jsonplaceholder.typicode.com/posts"

# page1 = httpx.get(url, params={"_page": 1, "_limit": 10}).json()
# page2 = httpx.get(url, params={"_page": 2, "_limit": 10}).json()
# page3 = httpx.get(url, params={"_page": 3, "_limit": 10}).json()
# print(len(page1), page1[0]["id"])
# print(len(page2), page2[0]["id"])
# print(len(page3), page3[0]["id"])
# print(page3[0]["title"])

# page4 = httpx.get(url, params={"_page": 7, "_limit": 10}).json()
# print(page4)

list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in range(1, 11):
    pagei = httpx.get(url, params={"_page": i, "_limit": 10}).json()
    print(pagei[0]["title"])
    print(pagei[0]["id"])


