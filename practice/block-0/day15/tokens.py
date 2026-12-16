from dataclasses import dataclass

@dataclass
class Message:
    role: str
    tokens: int


chat = [Message("user", 12), Message("assistant", 40), Message("user", 8)]

# def total_tokens(chat: list[str, int]) -> float:
#     now = 0
#     for cha in chat:
#         now = now + cha.tokens
#     return now
    
# print(total_tokens(chat))
    # A function total_tokens(chat) with full hints that returns all the tokens added up
# Print the result. It should be 60


# from dataclasses import dataclass

# @dataclass
# class Message:
#     role: str
#     tokens: int

# def big_messages(chat: list[Message], limit: int) -> list[int]:
#     sh = []
#     for cha in chat:
#         if cha.tokens > limit:
#             sh.append(cha.tokens)
#     return sh

# chat = [Message("user", 12), Message("assistant", 40), Message("user", 8)]
# print(big_messages(chat, 10))


# A. Keep the calls that took longer than max_seconds. 
# The class is ToolCall with name, seconds and ok:

@dataclass
class ToolCall:
    name: str
    seconds: float
    ok: bool = True

def slow_tools(calls: list[ToolCall], max_seconds: float) -> list[str]:
    br = []
    for call in calls:
        if call.seconds > max_seconds:
            br.append(call.seconds)
    return br