tools = ["search", "email", "payment"]
times = [350, 120, 900]

for tool, time in zip(tools, times):
    print(tool, time)