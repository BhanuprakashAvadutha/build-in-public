from pathlib import Path

MEMORY = Path("practice") / "memory.json"
print(MEMORY)


# unfinished (pathlib continues in review): names go in quotes after /
# spot = Path.home()  Users \ user \ Downloads \ "memory.json"
spot = Path.home() / "Downloads" / "Banu" / "memory.json"
print(spot)
print(spot.exists())
# spot.write_text("hello")   # crashes until the Banu folder exists (next: mkdir)