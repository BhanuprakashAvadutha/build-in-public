# Write a function get_albums():

# The address is https://jsonplaceholder.typicode.com/albums
# The cache file is albums.json, in the same folder

from pathlib import Path
import httpx
import json


def get_albums():
    print("from file")
    url = "https://jsonplaceholder.typicode.com/albums"
    file = Path(__file__).parent / "albums.json"
    if file.exists():
        with open(file, "r") as f:
            data = json.load(f)
    else:
        print("from server")
        data = httpx.get(url, timeout=5).json()
        with open("albums.json", "w") as f:
            json.dump(data, f)
    return data



print(len(get_albums()))
print(len(get_albums()))