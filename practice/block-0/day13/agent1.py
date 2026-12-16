from pathlib import Path
import json

file = Path(__file__).parent / "agent.json"
file.write_text('{"name": "scout", "runs": 3}')

text = file.read_text()
data = json.loads(text)

print(file.name)
print(text[0])
print(data["runs"] + 1)