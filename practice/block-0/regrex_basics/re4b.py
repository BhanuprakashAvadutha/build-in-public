log = """INFO agent started
ERROR search took 350 ms
INFO email took 120 ms
ERROR payment took 900 ms
ERROR search took 410 ms"""

import re
from collections import Counter

def get_failed_tools(log):
    total =[]
    for line in log.split("\n"):
        data = re.search(r"ERROR (\w+) took", line)
        if data is not None:
            aded = data.group(1)
            total.append(aded)
    return total


def count_failures(log):
    data = get_failed_tools(log)
    br = Counter(data)
    return br


result = count_failures(log)
print(result)
print(result["search"])
# Call get_failed_tools(log) to get the list.
# Return a Counter of that list.










# print(get_failed_tools(log))