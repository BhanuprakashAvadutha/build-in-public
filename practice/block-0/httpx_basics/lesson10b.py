# Write a function get_all_albums():

# The address is https://jsonplaceholder.typicode.com/albums
# Use 30 per page
# Return the full list
import httpx


def get_all_albums():
    page = 1
    list = []
    while True:
        url = "https://jsonplaceholder.typicode.com/albums"
        URL = httpx.get(url, params={"_page": page,"_limit": 30}).json()
        if URL == []:
            break
        page = page + 1
        list.extend(URL)
    return  list

print(get_all_albums())