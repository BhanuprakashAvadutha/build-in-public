#Build the address the safe way: here = Path(__file__).parent, 
# then notes_file = here / "agent_notes.json".
#If notes_file.exists(): open it and json.load it into notes.
#Else: notes = {}.
#print(notes)
#Expected on the first run: {}
import json
from pathlib import Path

here = Path(__file__).parent
notes_file = here / "agent_notes.json"

if notes_file.exists():                 # ASK
    with open(notes_file, "r") as f:
        notes = json.load(f)          # READ
else:
    notes = {}                       # empty notebook
print(notes)


