jobs = ["AI Engineer", "Data Analyst"]
found = []
for job in jobs:
    found.append(job)
print(found)


def double(n):
    print(n * 2)

answer = double(5)
print(answer)


calls = [{"tool": "search", "cost": 5}, {"tool": "email", "cost": 2}]

names = []
for call in calls:
    names.append(call["tool"])
print(names)