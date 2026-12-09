import os
from pathlib import Path

#def my_load_env(path):
 #   with open(path, "r") as f:            # address → open it
  #      for line in f:                  # loop over the CONTENTS
   #         key, value = line.strip().split("=")    # catch both pieces
    #        os.environ[key] = value       # put into the dict

#print("before:", "CLAUD_KEY" in os.environ)
#my_load_env(Path(__file__).parent / ".env")
#print("after:", "CLAUD_KEY" in os.environ)
#print(os.environ["CLAUD_KEY"])



def my_load(path):
    with open(path, "r") as f:
        for low in f:
            key, value = low.strip().split("=")
            os.environ[key] = value

my_load(Path(__file__).parent / ".env")
print(os.environ["AA"])