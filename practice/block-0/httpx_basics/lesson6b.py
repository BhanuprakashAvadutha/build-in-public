import httpx

def get_done(user_id):
    url = "https://jsonplaceholder.typicode.com/todos"
    r = httpx.get(url, params={"userId": user_id, "completed": "true"})
    todos = r.json()

    titles = []
    for todo in todos:
        titles.append(todo["title"])
    return titles

result = get_done(1)
print(len(result))
print(result[0])