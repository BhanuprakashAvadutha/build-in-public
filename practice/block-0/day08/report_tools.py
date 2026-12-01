import csv
from datetime import datetime
class RowError(Exception):
  pass


def check_row(row):
   name = row[0].strip().lower()
   if name == "":
    raise RowError("missing tool")
   if row[1].isdigit() == False:
    raise RowError("bad ms:" + row[1])
   return name

def log(event):
  stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
  with open("report.log", "a") as f:
      f.write(stamp + " " + event + "\n")

counts = {}