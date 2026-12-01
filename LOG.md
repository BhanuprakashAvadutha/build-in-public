# LOG
One line per day, newest first: `date · block · what I built · what broke · commit`

- 2026-12-01 · Block 0 · VS Code switch + modules (import x / from x import a, name-must-be-imported; split safe_report into report_tools + app) + venv/pip (build→activate→install httpx, pip list, freeze > requirements.txt, delete + rebuild with install -r, proved 0.28.1 global vs 0.29.0 venv) + BUILD web_tools/check_sites (status codes, catch httpx.ConnectError) · broke: Python typed into PowerShell; Activate\ps1; check_site call above try; except caught an error nobody raised; printed stale result in except · (this commit)
- 2026-11-30 · Block 0 · review (exceptions + counting + json) + custom errors (class X(Exception), multiple except) + BUILD safe_report: csv → check_row raises RowError → catch → timestamped log → count → json · broke: `if crea in total` checked the number not the name; isdigit without () (caught by testing the box alone); strftime called alone · 06b626a
- 2026-11-27 · Block 0 · building-block drills + mixed review (csv + strings + counting) + exceptions: try/except, raise, as e, matching error types, edge testing (book_ticket) · broke: raise TypeError but except ValueError → crash; >= 10 blocked 10 seats; used a counting dict for a sum · 0ef5aea
- 2026-11-26 · Block 0 · review users.json memory (found root cause: dict basics) + dict drill, txt vs json vs csv, csv writer/reader, datetime/strftime, timestamped agent log · broke: json.dump in the LOAD else → None; changed the wrong else; "" instead of " " in the log line · 88a8f61
- 2026-11-25 · Block 0 · review (counting, batches generator, trace) + files w/a/r, json dump/load, pathlib exists-guard, BUILD tool_tracker (load→update→save agent memory, 3 tests ✓) · broke: open() above the exists check; call[ok] without quotes; json.load used to save · 1f9dbb4
- 2026-11-22 · Block 0 · reviews: counting pattern (worked example → count_tools), @timer decorator (4 tries), indentation practice (9-line labels) · broke: timer "- 1" gave right answer by accident; else labelled at wrong level · abf9dff
- 2026-11-20 · Block 0 · reviews (spaced repetition) + tuples, sets, set comps, string methods (row 1 L2; rows 1–3 all L2) · broke: replace("TOOL: ") kept ': '; initials joined before splitting · 6f0e6c2
- 2026-11-19 · Block 0 · while, break/continue, range, enumerate, zip, dict comps, generators (row 2 L2) · broke: range step read as multiples (1,10,3); generator first written without a parameter · d2e7a4e
- 2026-11-18 · Block 0 · defaults, keyword args, *args, **kwargs, scope, closures, decorators (row 3 L2) · broke: count = count + 1 inside a function → UnboundLocalError · 1aecfcb
- 2026-11-17 · Block 0 · functions: def, return vs print, None, scope, label() + count_apply() · broke: price(a) used outer `job` not its parameter; tool_names() called itself → RecursionError · ac64282
- 2026-11-17 · Block 0 · comprehensions: [expr for x in items if cond], and, len · broke: print("a: ", x) gave a double space · 97303ce
- 2026-11-17 · Block 0 · loops + if/elif/else, counters, job filter · broke: indentation · 41fbbf5
- 2026-11-16 · Block 0 · lists & dicts, nested response["choices"][0] · broke: KeyError vs IndexError · 91fb0de
- 2026-11-16 · Block 0 · types: str/int/float/bool, conversion, / vs // · broke: "7"+str(1) gave 71, not 8 · 1d03cc7
- 2026-11-16 · P · set up build-in-public repo + coach · — · 66e7eca
