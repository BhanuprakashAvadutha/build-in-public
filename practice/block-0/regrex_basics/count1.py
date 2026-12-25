from collections import Counter

tools = ["search", "payment", "search"]

co = Counter(tools)
print(co.most_common(2))