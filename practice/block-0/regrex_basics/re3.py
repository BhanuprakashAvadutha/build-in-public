import re

log = """INFO agent started
ERROR search took 350 ms
INFO email took 120 ms"""

times = []
for line in log.split("\n"):
    m = re.search(r"took (\d+) ms", line)
    if m is not None:
        times.append(int(m.group(1)))

print(times)