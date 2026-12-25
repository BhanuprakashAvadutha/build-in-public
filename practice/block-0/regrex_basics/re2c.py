import re
def get_ms(k):
    m = re.search(r"took (\d+) ms", line)
    if m is None:
        return "None"
    else:
        return m.group(1)
    

print(type(get_ms("search took 350 ms")))

