# imports: os, Path, load_dotenv
# your ConfigError class and get_setting(name) from Box 1: in → return, else raise
# load_dotenv(Path(__file__).parent / ".env")
# loop over ["CLAUD_KEY", "OPENAI_KEY"], and for each name:
# try: value = get_setting(name), then print name and "found"
# except ConfigError as e: print "config problem:" and e
# after the loop, at the left edge: print("agent still running")


import os
from pathlib import Path
from dotenv import load_dotenv

#below dumped from day10

class ConfigError(Exception):
    pass



def get_setting(name):
    if name in os.environ:
        return os.environ[name]
    raise ConfigError(f"missing setting: {name}")

from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).parent / ".env")

for name in ["CLAUD_KEY", "OPENAI_KEY"]:
    try:
        value = get_setting(name)
        print(name, "found")
    except ConfigError as e:
        print("config problem:", e)

print("agent still running")