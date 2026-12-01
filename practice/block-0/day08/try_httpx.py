import httpx

r = httpx.get("https://api.github.com")
print(r.status_code)
print(httpx.__version__)