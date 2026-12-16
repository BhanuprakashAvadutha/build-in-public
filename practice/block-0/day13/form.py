import tomllib
from pathlib import Path

text = (Path(__file__).parent / "pyproject.toml").read_text()
data = tomllib.loads(text)

print(data["project"]["name"])
print(data["tool"]["setuptools"]["packages"])