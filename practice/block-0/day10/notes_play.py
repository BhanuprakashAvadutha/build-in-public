from pathlib import Path
import os

here = Path(__file__).parent
print(here.exists())   # write text into the file

notes = here / "notes.txt"          # a folder that does NOT exist yet
todo = notes / "todo.txt"

notes.mkdir(exist_ok=True)

todo.write_text("im happy to get and learn this fucntion")

dhro = todo.read_text()
print(dhro)




here = Path(__file__).parent
diary = here / "dairy"        # the folder's address
diary.mkdir(exist_ok=True)    # make the FOLDER

pepr = diary / "pepr.txt"        # the file's address, inside the folder
pepr.write_text("we are here")     # write into the FILE
print(pepr.read_text())

print(diary.exists())

here = Path(__file__).parent
for f in here.glob("*.json"):
    print(f.name)


here = Path(__file__).parent
for f in here.glob("*.py"):
    print(f.name)