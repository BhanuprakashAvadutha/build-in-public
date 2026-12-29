prices = [50, 120, 30]
total = 0

for price in prices:
    print("before:", price, total)
    total = price + total

print("total:", total)