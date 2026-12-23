# Write one function, get_not_done(user_id). It does the same job,
# but for todos that are not completed. In params, use "completed": "false".

import httpx

def get_not_done(user_id):
    url = "https://jsonplaceholder.typicode.com/todos"
    r = httpx.get(url, params={"userId": user_id, "completed": False})
    todos = r.json()

    total = []
    for todo in todos:
        total.append(todo["title"])
    return total


result = get_not_done(1)
print(len(result))
print(result[0])