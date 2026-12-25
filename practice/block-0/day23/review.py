from pathlib import Path
import httpx
import json

def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    file = Path(__file__).parent / "posts.json"

    if file.exists():
        print("from file")
        with open(file, "r") as f:
            posts = json.load(f)
    else:
        print("from url")
        posts = httpx.get(url, timeout=5).json()
        with open(file, "w") as f:
            json.dump(posts, f)

    return posts

print(len(get_posts()))
print(len(get_posts()))