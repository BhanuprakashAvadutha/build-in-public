import os
from dotenv import load_dotenv

load_dotenv()                          # STEP 3: open the jar, so .env lines go into the pocket

key = os.environ.get("API_KEY")        # STEP 4: take the spice out of the pocket
if key is None:
    raise RuntimeError("API_KEY missing. Add it to .env")

print("key loaded, starts with:", key[:4])