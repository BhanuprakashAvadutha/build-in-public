from itertools import chain

# monday = ["search", "email"]
# tuesday = ["payment"]

# for tool in monday:
#     print(tool)
# for tool in tuesday:
#     print(tool)

# for tool in chain(monday, tuesday):
#     print(tool)


bro = ["dark", "rak", "bro", "call"]
shia = ["lev", "elv", "car", "rrok"]
drag = ["call", "put", "call"]
for ca in bro:
    print(f"we are {ca} in good")

for ca in shia:
    print(f"hey we are {ca}")

for ca in drag:
    print(ca)

for ca in chain(bro, shia, drag):
    print(f"{ca} is the element from both")
