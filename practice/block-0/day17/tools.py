from dataclasses import dataclass

@dataclass
class ToolCall:
    name: str
    seconds: float
    ok: bool = True

def failed_tools(calls: ToolCall) -> list[str]:
    names = []
    for call in calls:
        if call.ok == False:
            names.append(call.name)
    return names