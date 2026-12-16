# A dataclass Message with two fields: role (text) and content (text)
# Two messages:
# m1: role "user", content "hello"
# m2: role "assistant", content "hi, how can I help?"
# Put both in a list: chat = [m1, m2]
# Loop over chat and print each message's role and content with a - between them

from dataclasses import dataclass

@dataclass
class message:
    role: str
    content: str

m1 = message("user", "hello")
m2 = message("assistant", "hi, how can i help?")

chat = [m1, m2]

for cha in chat:
    print(cha.role,"-", cha.content)

k2 = message("keo", 44)
print(k2)