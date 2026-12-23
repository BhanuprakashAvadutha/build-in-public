# progress.md
Learner: Bhanu · engineering-Python comfort ?/5 · 4–5 h/day × 6 days
Blocks: 0 🟨 P 🟨 1 ⬜ 2 ⬜ 3 🟨 4 🟨 5 ⬜ 6 ⬜ 7 ⬜ 8 ⬜ 9 ⬜ 10 ⬜   (⬜ not started · 🟨 partly covered · ✅ gate passed)
Current: Block 0 · day 19 (2026-12-23): httpx relearned from zero in 9 small lessons (httpx_basics/), teach-back passed · pagination + caching done (assisted) · next: re + collections
Artefacts: https://github.com/BhanuprakashAvadutha/build-in-public
Blocked on: —
Next session starts with: review (headers line cold, type hints for a list of objects, spend.py redo, comment_tool.py) → re + collections

## Block status
| Block | Status | Depth reached | Evidence | Artefact | Date |
|---|---|---|---|---|---|
| 0 Python for engineering | in progress — 10/14 topics L2 | L2 (L3 gate at end) | practice/block-0 day02–day12 | 4 CLIs → package → deployed URL | target ~2 Jan 2027 (full list, learner decision 12-17) |
| P Publishing spine | started | — | repo scaffolded 2026-11-16, pushed to GitHub 2026-11-17 | `build-in-public` | — |
| 1 Working software | partly covered (Git) | Git conflicts done Aug 2026 | — | tested, containerised repo, green CI | — |
| 2 LLM apps + tool calling | not started | 1 API call | — | Project 1 live | target ~early Jan 2027 (moved from 15 Dec) |
| 3 ML literacy | content covered | L2 mostly; P/R Guided | fraud_detection_pipeline (Aug 31) | metric report + pushed repo | — |
| 4 NN literacy | partly covered | GD + backprop Guided; tokens 5/10 | — | LoRA vs prompt post | — |
| 5 RAG | not started | — | — | Project 2 live | target Feb |
| 6 MCP + guardrails | not started | — | — | MCP server, 2 clients | target late Feb |
| 7 Agents (LangGraph) | not started | — | — | Project 3 live | target Mar |
| 8 Evals & reliability | not started | — | — | CI release gate | target Apr |
| 9 Production | not started | — | — | dashboards + runbook | target Apr |
| 10 Interviews | not started | — | — | 60+ applications | from 9 Mar |

## Block 0 topic gates (tick with evidence)
| Topic | Target | Status |
|---|---|---|
| Types, strings, lists, dicts, sets, tuples | L3 | types ✅ L2 gate 2026-11-16 (str/int/float/bool, conversion direction, / vs //) · lists & dicts ✅ L2 gate 2026-11-16 (indexing, -1/len-1, append, add/replace key, IndexError vs KeyError, nested response["choices"][0]["message"]["content"]) · tuples, sets, set comps, string methods (strip/lower/replace/startswith/split/join/slicing) ✅ L2 gate 2026-11-20 (Day 2b) · L3 gate pending (combined rows 1–3) |
| Control flow, comprehensions, generators | L3 | for/if/elif/else, nested if, counters, indentation ✅ L2 gate 2026-11-17 · list comprehensions ✅ L2 gate 2026-11-17 · while, break/continue, range, enumerate, zip, dict comps, generators (yield + genexpr) ✅ L2 gate 2026-11-19 (Day 3c) · set comps ✅ (Day 2b) · L3 gate pending (combined rows 1–3) |
| Functions, args/kwargs, scope, closures, decorators | L3 | functions: def, parameter vs argument, return vs print, None, scope ✅ L2 gate 2026-11-17 · defaults, keyword args, *args, **kwargs, local vs outer scope, closures, decorators ✅ L2 gate 2026-11-18 (Day 4b) · L3 gate pending (combined rows 1–3) |
| Files, `pathlib`, `json`, `csv`, `datetime` | L3 | open w/a/r, with, newline, json.dump/load, load→update→save memory ✅ L2 2026-11-25 (teach-back assisted: "w" safe because loaded first) · pathlib Path().exists() guard (exists→load else {}) ✅ L2 2026-11-25 · csv writer/reader, values come back str → int() ✅ L2 2026-11-26 · txt vs json vs csv compared ✓ (fixed: memory → json not txt) · datetime.now + strftime, timestamped append log ✅ L2 2026-11-26 · row 4 all L2, L3 gate pending · pathlib RELEARN 2026-12-08 ✅ L2: relative vs absolute (cwd), exists() = one exact address, Path(__file__).parent, / join, mkdir(exist_ok) folder vs write_text/read_text file, glob, .name (day10/path_play.py, notes_play.py) |
| Exceptions: raise, catch, custom errors | L3 | try/except ValueError, loop survives bad data, except-only-matching-type, raise in tool / catch in caller, as e, ValueError vs TypeError, edge testing ✅ L2 2026-11-27 · custom errors class X(Exception): pass, multiple except blocks, different actions per error ✅ L2 2026-11-30 · row 5 all L2, L3 gate pending |
| Modules, packages, `venv`, pip, `pyproject.toml` | L3 | modules: import x vs from x import a, names-must-be-imported, multi-file app ✅ L2 2026-12-01 · venv build/activate/deactivate, pip install/list, freeze > requirements.txt, install -r rebuild, .venv gitignored ✅ L2 2026-12-01 (gate: 3 rebuild commands from memory) · os.environ, .get default vs raise, .env + python-dotenv, .gitignore lock, .env.example ✅ L2 2026-12-02 · pyproject.toml + pip install -e . ✅ L2 assisted 2026-12-18 (diagnosed errors A+B, where to install ✓; 0.0.0 + when-not-to-package given as answers → cold re-check 12-19) (own package bhanu_testing/bhanubox from blank; fixed empty toml, folder ≠ packages, renamed [project] label, name clash; reinstall rule 4/4). Open: what 0.0.0 means → review |
| Config & secrets: `os.environ`, `.env`, `load_dotenv`, `.gitignore`, `.env.example` | L3 | RELEARN 2026-12-09 ✅ L2: 3 things (file on disk / dict in running program / copier), built own my_load_env (open+split+os.environ[k]=v), load → get_setting raises ConfigError → caller try/except (day12/settings.py), never print secrets, git check-ignore, .env.example. Teach-back slip: thinks os.environ is empty until load_dotenv (it always has Windows settings) |
| Type hints, dataclasses | L2 | todo |
| `re`, `collections`, `itertools`, `functools` | L2 | todo |
| HTTP with `httpx`, JSON APIs, pagination, caching | L3 | `requests` taught · httpx.get, status codes 2xx/4xx/5xx, catch httpx.ConnectError ✅ L1–2 2026-12-01 · 2026-12-23: 9 lessons from zero, tool get_email (not found / down / email) + 3 tests, headers assisted · RELEARN 2026-12-08: 404/500 = normal reply vs ConnectError = no reply, r.text (str) vs r.json() (dict), check_site tool returns code/"down" (day10/check_site.py) ✅ L2 · query params ✅ L2 assisted 2026-12-21: get_titles(user_id) + 3 tests (day19). Re-check: loop over the full list, print vs return · headers, timeouts, pagination, caching todo |
| `logging` | L2 | ✅ L2 assisted 2026-12-18: levels, default WARNING, file output, configure-first rule, report() tool + 3 tests (day18). Re-check: expected value from the rule; log level vs returned word |
| `asyncio` basics | L2 | todo |
| Debugging: `pdb`, tracebacks | L3 | todo |
| First pytest | L2 | ✅ L2 2026-12-17: assert, test_ naming, run command from memory, 5 tests for good_jobs + blank-file cheap_calls with 4 tests; exact-edge test proven to fail when <= becomes < (day16). Assisted: choosing the edge case, expected value from the rule (not copied from output) → cold re-check 12-18 |
