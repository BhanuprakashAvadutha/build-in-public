from pathlib import Path

here = Path(__file__).parent
logs = here / "logs"             # FOLDER address
today = logs / "today.txt"       # FILE address, inside the folder

print(logs.exists(), today.exists())     # line A
logs.mkdir(exist_ok=True)
print(logs.exists(), today.exists())     # line B
today.write_text("started")
print(logs.exists(), today.exists())     # line C