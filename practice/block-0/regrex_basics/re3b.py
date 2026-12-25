import re

log = """model used 820 tokens
model failed
model used 100 tokens
model used 45 tokens"""


def get_all_tokens(log):
    total = []
    for line in log.split("\n"):
        do = re.search(r"used (\d+) tokens", line)
        if do is not None:
            total.append(int(do.group(1)))
    return total

print(get_all_tokens(log))
print(sum(get_all_tokens(log)))
print(get_all_tokens("model used 5 tokens"))