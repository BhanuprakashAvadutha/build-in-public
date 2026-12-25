# Write a function get_tokens(line). 
# It does the same job, but the text is different:
import re
def get_tokens(line):
    m = re.search(r"used (\d+) tokens", line)
    if m is None:
        return 0
    return int(m.group(1))

print(get_tokens("call 7: model used 820 tokens"))
print(get_tokens("call 8: model failed"))