# 2026-11-22 - spaced-repetition reviews (counting pattern, @timer) + indentation practice (from Colab, written by me)
# '# NOTE:' = task text, '# BROKE:' = code that doesn't run (kept so you can see the attempt).

# NOTE: counting a list of dicts. Write count_roles(msgs) that returns how many messages each role has:


# NOTE: must print:

# NOTE: {'user': 2, 'assistant': 1}

def count_roles(msgs):
    count = {}
    for m in msgs:
       role = m["role"]
       if role in count:
           count[role] = count[role] + 1
       else:
           count[role] = 1
           print("after", role, "->", count)
    return count


msgs = [
    {"role": "user", "content": "hi"},
    {"role": "assistant", "content": "hello"},
    {"role": "user", "content": "find jobs"},
]
print(count_roles(msgs))

def count_roles(msgs):
    counts = {}                          # 1. empty dict: nothing counted yet
    for m in msgs:                       # 2. look at each message
        role = m["role"]                 # 3. take its role (from Step 1)
        if role in counts:               # 4. seen this role before?
            counts[role] = counts[role] + 1    #    yes: add 1
        else:
            counts[role] = 1             #    no: first time, so start at 1
        print("after", role, "->", counts)   # (just to watch it work)
    return counts                        # 5. AFTER the loop: hand back the dict

print(count_roles(msgs))

def count_tools(calls):
   boom = {}
   for c in calls:
       tool = c["tool"]
       if tool in boom:
          boom[tool] = boom[tool] + 1
       else:
          boom[tool] = 1
       print("after", tool, "->", boom)
   return boom

calls = [{"tool": "search"}, {"tool": "read_url"}, {"tool": "search"}, {"tool": "search"}, {"tool": "read_url"}]
print(count_tools(calls))

# NOTE: Write a decorator timer that prints how long the function took:

# NOTE: import time

# NOTE: @timer
# NOTE: def slow_search(query):
# NOTE:     time.sleep(0.5)
# NOTE:     return "results for " + query

# NOTE: print(slow_search("RAG"))
# NOTE: must print:

# NOTE: slow_search took 0.5 seconds
# NOTE: results for RAG

import time
def timer(fun):
  def wrapper(*a, **b):
    start = time.time()
    results = fun(*a, **b)
    end = time.time()             # just read the clock, no "- 1"
    spend = end - start           # later minus earlier
    print(fun.__name__, "took", round(spend, 1), "seconds")
    return results
  return wrapper





@timer
def slow_search(query):
    time.sleep(0.5)
    return "results for " + query

print(slow_search("RAG"))

def timer(fun):
  def wrapper(*a, **b):
    start = time.time()
    fun()
    spend = time.time() - 1
    print(fun, "with time taken", spend)
    return fun
  return wrapper




@timer
def slow_search(query):
    time.sleep(0.5)
    return "results for " + query



msgs = [
    {"role": "user", "content": "hi"},
    {"role": "assistant", "content": "hello"},
    {"role": "user", "content": "find jobs"},
]

# BROKE: def count(msgs):
# BROKE:     for msg in msgs:
# BROKE:         count = {}
# BROKE:         took = msg["role"]
# BROKE:       if to in count:   -> IndentationError: if/else not lined up with the loop body
# BROKE:            to["role"] = count["role"] + 1
# BROKE:       else:
# BROKE:           to["role"] = 1
# BROKE:         print("this is counting after", a)
# BROKE:     return count
# BROKE: 
# BROKE: print(count(msgs))

# BROKE: for a in dash:

for n in [1, 2, 3]:
    if n > 1:
        print("hi", n)

for n in [1, 2, 3]:
    if n > 1:
        print("hi", n)

for n in [1, 2, 3]:
    if n > 1:
        pass
    print("hi", n)

for n in [2]:
    if n > 1:
        pass
print("hi", n)

# NOTE: L1  def check(scores):
# NOTE: L2      passed = 0
# NOTE: ...

def check(scores):
    passed = 0
    for s in scores:
        if s >= 50:
            passed = passed + 1
        else:
            print("fail", s)
    print("done loop")
    return passed

print(check([70, 30, 90, 10]))

