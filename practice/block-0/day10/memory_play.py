import json

memory = {"https://python.org": 200, "https://fake.com": "down"}

with open("memory.json", "w") as f:     # SAVE: open notebook to write
    json.dump(memory, f)                 # dict → text, into the file
print("saved")

with open("memory.json", "r") as f:     # LOAD: open notebook to read
    back = json.load(f)                  # text in file → dict
print(back)
print(type(back))


croma = {"we are here the tool is managed by the comapany": "lead", "we are happy to save this as thread and we are happy to ge that done": "that day"}

with open("today_memory.json", "w") as f:
    json.dump(croma, f)
    print("savedthismemory")


with open("today_memory.json", "r") as f:
    data = json.load(f)
    print(data)
    print(type(data))


with open("memory.json", "r") as f:
    raw = f.read()          # read the file as plain text, no json
print(raw)
print(type(raw))


import pathlib

Path(memory.json).exists()


