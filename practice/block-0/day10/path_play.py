from pathlib import Path

print(__file__)                 # full address of THIS .py file
here = Path(__file__).parent    # .parent = the folder it sits in
print(here)
    # cwd = "current working directory" = where am I standing?     # the full address Python actually uses


memory = here / "memory.json"   # / joins: folder + file name
print(memory)
print(memory.name)              # .name = just the last part
print(memory.exists()) 