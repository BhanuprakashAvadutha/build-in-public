import httpx

def send_key(key):
    url = "https://httpbin.org/bearer"
    r = httpx.get(url, headers={"Authorization": f"Bearer {key}"})
    data = r.json()
    return data["token"]

print(send_key("agent-123"))
print(send_key("test-456"))