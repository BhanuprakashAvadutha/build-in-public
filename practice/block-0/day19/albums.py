import httpx
URL= "https://jsonplaceholder.typicode.com/albums"

def get_titles(user_id):
    url = httpx.get(URL, params={"userId": user_id})
    titel = url.json()

    total = []
    for ti in titel:
            total.append(ti["title"])
    return total

print(get_titles(1))
