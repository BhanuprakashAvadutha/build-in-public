# lru2.py in regrex_basics. Write a function double(n):

# Import lru_cache at the top.
# Put @lru_cache directly above def.
# Inside: print working..., then return n * 2.

from functools import lru_cache

# @lru_cache
# def run(a, b):
#     print("working")
#     print("closed")
#     return a * b

# print(run(2,4))
# print(run(2,4))
# print(run(5,4))
# print(run(2,4))


# Create lru2.py in regrex_basics. Write a function double(n):

# Import lru_cache at the top.
# Put @lru_cache directly above def.
# Inside: print working..., then return n * 2.

@lru_cache
def double(n):
    print("meal preparing")
    return n *2

print(double(4))
print(double(7))
print(double(4))
print(double(7))