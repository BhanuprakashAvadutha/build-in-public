# Make a function get_cities() that asks for all users and returns a list of their cities.
# Outside the function, call it, keep the result, and print it.

import httpx

def get_cities():
    r = httpx.get("https://jsonplaceholder.typicode.com/users")
    data = r.json()
    full=[]
    for da in data:
        full.append(da["address"]["city"])
    return full


print(get_cities())