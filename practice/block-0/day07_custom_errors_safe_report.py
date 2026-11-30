# Day 7 (2026-11-30): building-block drills, mixed review (exceptions + counting + json),
# custom errors (class X(Exception)), multiple except blocks, BUILD safe_report (5 boxes).
# Extracted from the saved Colab page; "# [notes]" = pasted instructions.

# ---- cell (pre) ----

# [notes] Task:

# [notes] Count the good calls per tool. A call is good if int(call["ms"]) works.
# [notes] For a bad one, print bad ms: calc oops.
# [notes] Save the counts to good_calls.json, then load and print them.
# [notes] Expected:

# [notes] bad ms: calc oops
# [notes] {'search': 2, 'email': 1, 'calc': 1}

# ---- cell (pre) ----
import json
calls = [
    {"tool": "search", "ms": "120"},
    {"tool": "calc",   "ms": "oops"},
    {"tool": "search", "ms": "95"},
    {"tool": "email",  "ms": "200"},
    {"tool": "calc",   "ms": "40"},
]

total = {}
for x in calls:
  pro = x["tool"]
  try:
     crea = int(x["ms"])
     if pro in total:
       total[pro] = total[pro] + 1
     else:
       total[pro] = 1
  except:
    print(f"bad ms:", x["tool"], x["ms"])
print(total)

with open("call.json", "w") as f:
  json.dump(total, f)


with open("call.json", "r") as f:
   k =json.load(f)
   print(k)

# ---- cell (pre) ----
class low_seat(Exception):
     pass
class high_seat(Exception):
    pass

def booking(seat):
      if seat < 0:
        raise low_seat("seats not less than 0")
      if seat > 10:
        raise high_seat("seats shoud not more than 10")
      return "booked" + str(seat)
 
try:
    print(booking(-2))
except low_seat as e:
    print("ask for more seats:", e)
except high_seat as e:
    print("ask user to book low:", e)

# ---- cell (pre) ----
class SeatError(Exception):
    pass

class PaymentError(Exception):
    pass

def book(seats, money):
    if seats > 10:
        raise SeatError("max 10 seats")
    if money < seats * 100:
        raise PaymentError("not enough money")
    return "booked " + str(seats)

try:
    print(book(13, 5022))
except SeatError as e:
    print("ask user for fewer seats:", e)
except PaymentError as e:
    print("ask user to pay more:", e)

# [notes] # ---- cell (pre) ----
# [notes] An agent calls a weather tool. Create 2 custom errors:

# [notes] CityError: the city is an empty string ""
# [notes] ToolDownError: the city is "mars" (pretend the tool can't reach Mars 🚀)

# [notes] Write get_weather(city), which raises the right error, or returns "sunny in " + city.

# [notes] Loop over ["delhi", "", "mars", "goa"] with 2 except blocks.

# [notes] Expected:

# [notes] sunny in delhi
# [notes] please give a city name
# [notes] tool is down, try later
# [notes] sunny in goa

# [notes] Send your 3 predictions, then your code and output.

# ---- cell (pre) ----
class CityError(Exception):
    pass

class ToolDownError(Exception):
    pass

def get_weather(city):
    if city == "":
        raise CityError()
    if city == "mars":
        raise ToolDownError()
    return "sunny in " + city

for item in ["delhi", "", "mars", "goa"]:
    try:
        print(get_weather(item))
    except CityError:
        print("please give a city name")
    except ToolDownError:
        print("tool is down, try later")

# ---- cell (pre) ----
import csv
rows = [["tool", "ms"],
        ["Search ", "120"],
        ["", "50"],          # missing tool name
        ["calc", "oops"],    # bad ms
        [" SEARCH", "95"],
        ["email", "200"],
        ["email", "50"]]
with open("calls.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)


# ---- BUILD: safe_report (final, all 5 boxes; verified from a clean folder) ----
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

counts = {}                                   # L0 notebook before the loop

with open("calls.csv", "r") as f:
    for row in csv.reader(f):
        if row[0] == "tool":
            continue
        try:
            name = check_row(row)
            if name in counts:
                counts[name] = counts[name] + 1
            else:
                counts[name] = 1
        except RowError as e:
            log("skipped: " + str(e))

print(counts)

with open("report.log", "r") as f:
    print(f.read())

with open("report.json", "w") as f:
    json.dump(counts, f)

with open("report.json", "r") as f:
    kr = json.load(f)
    print(kr)
