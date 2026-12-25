import re

line = "ERROR search took 350 ms"

m = re.search(r"ERROR (\w+) took", line)
print(m.group(1))