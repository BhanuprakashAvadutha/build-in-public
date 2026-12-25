import re

def get_ms(line: str) -> int:
    m = re.search(r"took (\d+) ms", line)
    if m is None:
        return 0
    return int(m.group(1))

print(get_ms("2026-12-24 ERROR search took 350 ms"))
print(get_ms("2026-12-24 INFO agent started"))
print(type(get_ms("search took 350 ms")))