from dataclasses import dataclass

@dataclass
class ToolCall:
    name: str
    cost: int

calls = [ToolCall("search", 5), ToolCall("email", 2), ToolCall("search", 4)]

# Now write two functions below it, with type hints:
def total_cost(calls: ToolCall) -> list[int]:
    total = 0
    for call in calls:
        total = call.cost + total
    return total


def costly_names(calls: ToolCall, limit: int) -> list[str]:
    name_list = []
    for call in calls:
        if call.cost > limit:
                name_list.append(call.name)
    return name_list


print(total_cost(calls)) 
print(costly_names(calls, 3))

# 11