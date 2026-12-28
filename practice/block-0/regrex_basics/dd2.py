from collections import defaultdict

calls = [
    {"tool": "search", "ms": 350},
    {"tool": "email", "ms": 120},
    {"tool": "search", "ms": 410},
]

groups = defaultdict(list)
for call in calls:
    groups[call["tool"]].append(call["ms"])

print(groups["search"])
print(groups["email"])