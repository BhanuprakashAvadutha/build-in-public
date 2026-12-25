import re

line = "2026-12-24 ERROR search took 350 ms"

m = re.search(r"took (\d+) ms", line)
print(m.group(1))

m1 = re.findall(r"\d+", line)
print(m1)

r = re.search(r"ERROR (search) took", line)
print(r.group(1))