from itertools import islice

# lines = ["line 1", "line 2", "line 3", "line 4", "line 5"]

# for line in islice(lines, 2):
#     print(line)


from itertools import islice

tools = ["call", "search", "data", "debug", "search"]

for tool in islice(tools,3):
    print(tool)