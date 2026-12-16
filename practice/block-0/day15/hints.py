# It takes name (text) and steps (a whole number)
# It returns the text scout can take 5 steps, using the values passed in
# It has a hint on both inputs and on what it returns

# def make_prompt(name: str, steps: int) -> str:
#     return f"{name} can take {steps} steps"


# print(make_prompt("scout", 5))

# Write count_tools(calls), which counts how many times each tool was used. 
# It's the counting pattern you already know. 
# Add hints: it takes a list of texts and returns a dict of text → whole number.

# def count_tools(calls: list[str]) -> dict[str: int]:
#     data = {}
#     for call in calls:
#         if call in data:
#             data[call] = data[call] + 1
#         else: 
#             data[call] = 1
#     return data

# print(count_tools(["search", "read", "search"]))


# write get_runs(data, name):

# data is a dict of text → whole number, and name is a text
# If the name is in the dict, return its number. If not, return None
# Put hints on both inputs and on the return


def get_runs(data: dict[str: int], name: str) -> int | None:
    if name in data:
        return data[name]
    else:
        return None 


runs = {"search": 2, "read": 1}
print(get_runs(runs, "search"))
print(get_runs(runs, "email"))