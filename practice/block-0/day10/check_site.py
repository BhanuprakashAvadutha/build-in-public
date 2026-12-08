import httpx
def check_site(url):
    try:
        r = httpx.get(url)
        return r.status_code
    except httpx.ConnectError as e:
        return "down"


sites = ["https://httpbin.org/status/200", "https://httpbin.org/status/404", "https://this-site-does-not-exist-xyz123.com"]

for site in sites:
    print(site, check_site(site))
