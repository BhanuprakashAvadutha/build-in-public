from web_tools import check_site
import httpx
sites = ["https://api.github.com", "https://www.google.com", "https://httpbin.org/status/404", "https://this-site-does-not-exist-xyz123.com"]

for site in sites:
    try:
        result = check_site(site)
        if result == 200:
            print("this is working:", result, site)
        else:
            print("this is not working:", result, site)
    except httpx.ConnectError:
        print("this site does not exist or is not accessible:", site)
