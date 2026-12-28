import re

log = """ravi paid 50 rupees
sita left the shop
john paid 75 rupees"""

# def get_amounts(log: str) -> list[int]:
#     amounts = []
#     for line in log.split("\n"):
#         m = re.search(r"paid (\d+) rupees", line)
#         if m is not None:
#             amounts.append(int(m.group(1)))
#     return amounts

# print(get_amounts(log))
# print(sum(get_amounts(log)))

log = """ravi cry 3 hours
bhanu cry 4 hours
sita cry 12 hours
raju cry 9 hours"""
def get_Amounts(log):
    amount = []
    for line in log.split("\n"):
        m = re.search(r"cry (\d+) hours", line)
        if m is not None:
            amount.append(int(m.group(1)))
    return amount

print(get_Amounts(log))