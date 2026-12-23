import httpx

url = "https://httpbin.org/delay/3"

try:
    r = httpx.get(url, timeout=10)
    print(r.status_code)
    print(r.json())
except httpx.TimeoutException:
    print("too slow")

print("agent still running")