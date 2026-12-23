import httpx

def get_email(user_id: int) -> str:
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        r = httpx.get(url, timeout=5)
    except (httpx.ConnectError, httpx.TimeoutException):
        return "down"

    if r.status_code == 404:
        return "not found"

    user = r.json()
    return user["email"]

print(get_email(1))
print(get_email(3))
print(get_email(99))