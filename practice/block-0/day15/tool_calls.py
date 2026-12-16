from dataclasses import dataclass

@dataclass
class ToolCall:
    name: str
    seconds: float
    ok: bool = True


def total_seconds(calls: dict[str: float]) -> float:  
    total = 0
    for call in calls:
            total = total + call.seconds
    return total 

calls = [
    ToolCall("search", 1.5),
    ToolCall("read", 0.5),
    ToolCall("email", 2.0, False),
]

print(calls[0])
print(calls[2].ok)
print(total_seconds(calls))