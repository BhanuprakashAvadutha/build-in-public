from memory_tools import load_memory, save_memory
from web_tools import check_site
import httpx

memory = load_memory("memory.json")
sites = ["https://www.python.org", "https://httpbin.org/status/404", "https://example.com/fake", "https://this-site-does-not-exist-xyz123.com"]

for site in sites:
    try:
        status_code = check_site((site))
        memory[site] = status_code
    except httpx.ConnectError:
        memory[site] = "down"
save_memory("memory.json", memory)
print(memory)
