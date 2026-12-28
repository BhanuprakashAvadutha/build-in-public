orders = [
    {"name": "Ravi", "price": 50},
    {"name": "Sita", "price": 30},
    {"name": "Ravi", "price": 20},
]

from collections import defaultdict

data = defaultdict(list)

for order in orders:
    data[order["name"]].append(order["price"])


# print Ravi's basket and Sita's basket. You should get:

# [50, 20]
# [30]

print(data["Ravi"])
print(data["Sita"])

print(data)