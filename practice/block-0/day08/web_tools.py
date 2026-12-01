import httpx
def check_site(text):
    find = httpx.get(text)
    return find.status_code