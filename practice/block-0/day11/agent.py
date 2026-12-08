#Box 1: LOAD
#imports: json, Path, httpx
#copy your check_site function from Day 10 (retyping it is even better)
#memory_file = Path(__file__).parent / "agent_memory.json"
#the guard: if the file exists → json.load it into memory, else → memory = {}
#print("remembered:", len(memory), "sites")

from pathlib import Path
import json
import httpx


def check_site(url):
    try: 
        r = httpx.get(url)
        return r.status_code
    except httpx.ConnectError as e:
        return "down"

here =  Path(__file__).parent
memory_file = here / "agent_memory.json"

if memory_file.exists():
    with open(memory_file, "r") as f:
        memory = json.load(f)
else: 
    memory = {}

print("remembered", len(memory), "sites")


#Box 2: UPDATE

#loop over the 3 sites from Day 10, and for each one: memory[site] = check_site(site)

sites = ["https://httpbin.org/status/200", "https://httpbin.org/status/404", "https://this-site-does-not-exist-xyz123.com"]

for site in sites:
    memory[site] = check_site(site)

#Box 3: SAVE

#open memory_file with "w" and json.dump(memory, f)
#print(memory)
with open(memory_file, "w") as f:
    json.dump(memory, f)
print(memory)
