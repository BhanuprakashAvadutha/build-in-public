import httpx

try:
    r = httpx.get("https://this-site-does-not-exist-123.com")
    print(r.status_code)
except httpx.ConnectError:
    print("no reply")

print("agent still running")