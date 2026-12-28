# Write a function expensive(prices, limit) that returns a list of all prices bigger than the limit. 
# At the bottom, add:

# 

def expensive(prices, limit):
    total = []
    for price in prices:
        if price > limit:
            total.append(price)
    return total


print(expensive([50, 120, 30, 200], 100))