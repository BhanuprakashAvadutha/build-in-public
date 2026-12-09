import os
from pathlib import Path
from dotenv import load_dotenv

print("before:", "DEMO_KEY" in os.environ)
  # the copier: file → dict

print("after:", "DEMO_KEY" in os.environ)
print(os.environ["DEMO_KEY"])


print(os.environ["CLAUD_KEY"])

print(os.environ["AA"])
