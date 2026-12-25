from pathlib import Path
import json
import httpx

def check_key(api_key):
    url = "https://httpbin.org/bearer"
    URL = httpx.get(url, headers={"Authorization": f"Bearer {api_key}"})
    data = URL.json()
    return URL.status_code

print(check_key("abc-789"))

# 