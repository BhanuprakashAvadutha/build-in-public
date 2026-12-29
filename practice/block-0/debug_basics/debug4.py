def add_tax(price: int) -> int:
    return int(price) + 10

prices = [100, "200", 300]

for price in prices:
    print(add_tax(price))