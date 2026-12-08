from pathlib import Path

print(__file__)                 # full address of THIS .py file
here = Path(__file__).parent    # .parent = the folder it sits in
print(here)
    # cwd = "current working directory" = where am I standing?     # the full address Python actually uses
