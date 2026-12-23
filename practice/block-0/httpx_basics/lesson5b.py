import httpx

def check_site(url):
    try:
        r = httpx.get(url)
        return r.status_code
    except httpx.ConnectError:
        return "down"

sites = ["https://jsonplaceholder.typicode.com/users/1","https://jsonplaceholder.typicode.com/users/9999","https://this-site-does-not-exist-123.com"]

for site in sites:
    print(check_site(site))


    

