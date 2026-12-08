from pathlib import Path

print(__file__)
sro = Path(__file__).exists()
pro = Path(__file__).parent
print(sro)

bro = pro/"whe.json"
print(bro.exists())

