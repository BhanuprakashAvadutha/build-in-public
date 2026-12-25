import re

text = "order 45 has 3 items, total 1200"

print(re.findall(r"\d+", text))