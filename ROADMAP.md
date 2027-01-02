# Learning roadmap: AI / agent engineer

This is the single list of **every topic, what it covers, the target level, and where I am**.
It is updated at the end of every session. The rule: no topic is closed until every sub-topic reaches its target level.

**Levels:** L1 = can read code that uses it · L2 = can build with it, no tutorial open · L3 = can build from a blank file, fix a seeded bug, explain the trade-offs in 90 s, and name one failure mode · L4 = can design and teach it.
**Status:** ✅ reached target · 🟡 started, below target · ⬜ not started

Last updated: 2027-01-02 (Day 26)

---

## All blocks

| # | Block | Target | Status | Planned dates (revised 2026-12-09) | Public artefact |
|---|---|---|---|---|---|
| 0 | Python for engineering | L3 | 🟡 13 of 14 topics taught to L2, project left | 16 Nov → **~9 Jan** (estimate, latest ~13 Jan) | 4 CLIs → `mytools/` package + 3 tests + 1 deployed URL |
| P | Publishing (runs all along) | — | 🟡 repo live | ongoing | `build-in-public` repo, weekly posts |
| 1 | Working software: Git, pytest, SQL, Docker, CI | L3 | 🟡 Git basics done (Aug) | ~3 Jan → ~16 Jan | tested, containerised repo, green CI badge |
| 2 | LLM apps + tool calling | L3 | ⬜ (1 API call done) | ~17 Jan → ~6 Feb | **Project 1 live** |
| 3 | ML literacy | L2 | 🟡 mostly covered (Aug) | after Block 2 | classifier + metric report |
| 4 | Neural-net literacy | L1–2 | 🟡 partly (Aug) | after Block 3 | LoRA vs prompt comparison |
| 5 | RAG | L3 | ⬜ | Feb | **Project 2 live** |
| 6 | MCP + guardrails | L3 | ⬜ | late Feb | MCP server used by 2 clients |
| 7 | Agents (LangGraph) | L3 | ⬜ | Mar | **Project 3 live** |
| 8 | Evals & reliability | L3 | ⬜ | Apr | CI gate that fails on regression |
| 9 | Production & observability | L3 | ⬜ | Apr | deployed + dashboards + runbook |
| 10 | Interviews & market | L2–3 | ⬜ | from Mar | 60+ applications, mocks |

Block 0 is about 5 weeks behind the original plan (it was meant to end 30 Nov). Target set 17 Dec: 2 Jan. New estimate 29 Dec: 9 Jan, at 6 study days a week (Block 1 then starts about 11 Jan, one week later than in the table).
Later dates move by up to 5 weeks unless we catch up. This is reviewed at the end of every block.

---

## Block 0: Python for engineering (detail)

| # | Topic | Target | Status | Sub-topics: what is covered | Evidence |
|---|---|---|---|---|---|
| 1 | Types, strings, lists, dicts, sets, tuples | L3 | 🟡 L2 | ✅ str/int/float/bool, conversion, `/` vs `//` · ✅ lists: index, `-1`, append · ✅ dicts: read/add/replace key, `in` checks keys, KeyError vs IndexError, nested `["choices"][0]` · ✅ list of dicts · ✅ tuples + unpacking · ✅ sets, set comps, `.add()` · ✅ string methods: strip/lower/replace/startswith/split/join, slicing · ⬜ L3 gate | day02, day02b |
| 2 | Control flow, comprehensions, generators | L3 | 🟡 L2 | ✅ for / if / elif / else, counters, indentation · ✅ while, break/continue · ✅ range, enumerate, zip · ✅ list/dict/set comprehensions · ✅ generators (`yield`, genexpr) · ⬜ L3 gate | day03, day03b, day03c |
| 3 | Functions, args/kwargs, scope, closures, decorators | L3 | 🟡 L2 | ✅ def, parameter vs argument, return vs print, None · ✅ defaults, keyword args, `*args`, `**kwargs` · ✅ scope (read outside / `=` makes local) · ✅ closures · ✅ decorators (`@timer`, wrapper vs decorator) · ⬜ L3 gate | day04, day04b |
| 4 | Files, `pathlib`, `json`, `csv`, `datetime` | L3 | 🟡 L2 | ✅ open w/a/r, `with`, newline · ✅ json dump/load, load → update → save memory, first-run guard · ✅ csv writer/reader (values come back as str) · ✅ datetime.now + strftime, timestamped log · ✅ pathlib: relative vs absolute, `exists()`, `Path(__file__).parent`, `/` join, `mkdir` (folder) vs `write_text`/`read_text` (file), `glob`, `.name` · ⬜ L3 gate | day05, day05b, day10, day11 |
| 5 | Exceptions, custom errors | L3 | 🟡 L2 | ✅ try/except, `as e`, matching types, edge tests · ✅ raise in the worker / catch in the caller · ✅ custom errors `class X(Exception)`, multiple except · ⬜ L3 gate | day06, day07, day12/settings.py |
| 6 | Modules, packages, `venv`, pip, `pyproject.toml` | L3 | 🟡 L2 (half) | ✅ `import x` / `from x import a`, multi-file app · ✅ venv build/activate, pip install, freeze → requirements.txt, install -r · ✅ import from a folder, how `import` searches (`sys.path`, site-packages) · ✅ L2 (assisted; `0.0.0` meaning: cold re-check 12-19) `pyproject.toml` (3 fixed sections, you change only the values) + `pip install -e .` from the toml folder, import from any folder, code change = no reinstall vs ID-card change = reinstall, unique package names (own bhanu_testing → bhanubox, 2 install errors fixed) · ⬜ L3 gate | day08, day13 |
| 7 | Config & secrets | L3 | 🟡 L2 | ✅ `os.environ` (a dict, always holds Windows settings) · ✅ `.get` default vs `[ ]` / raise for secrets · ✅ `.env` file + `load_dotenv` (own version built) · ✅ `.gitignore`, `git check-ignore`, `.env.example` · ✅ never print secrets · ⬜ L3 gate | day09, day12 |
| 8 | Type hints, dataclasses, protocols | L2 | 🟡 | ✅ hints on inputs + return, `list[str]`, `dict[str, int]`, `int \| None` · ✅ `@dataclass`: fields, defaults, list of objects, what it catches (missing) and doesn't (wrong type) · 🟡 hint for a list of objects (`list[Message]`): cold re-check · ✅ protocols (L1: read) · ⬜ task: full hints on the package | day15 |
| 9 | First pytest | L2 | ✅ L2 | ✅ `assert`, test functions, `test_` naming · ✅ running pytest (`-v`, one file / whole folder), reading a failure (real vs expected) · ✅ tests that really fail when the code breaks (normal, exact edge, empty, nothing matches) | day16 |
| 10 | `logging` | L2 | ✅ L2 (assisted) | ✅ levels (debug/info/warning/error), default = WARNING · ✅ log to a file, `basicConfig` before the first log · ✅ tool file only logs, main script configures · ⬜ replace every `print()` (in the project) | day18 |
| 11 | HTTP: `httpx`, JSON APIs, pagination, caching | L3 | 🟡 L2 (assisted) | ✅ `httpx.get`, status codes, 404/500 = reply vs ConnectError = no reply · ✅ `r.text` (str) vs `r.json()` (dict) · ✅ `check_site` tool · ✅ query params · 🟡 headers (idea ✓, code assisted: cold redo) · ✅ timeouts (assisted) · ✅ own tool `get_email` with 3 tests (assisted) · ✅ pagination: loop until an empty page (assisted) · ✅ caching to a file (assisted) · ⬜ cold redo: headers, pagination, caching · ⬜ L3 gate | day08, day10, day19, httpx_basics |
| 12 | `re`, `collections`, `itertools`, `functools` | L2 | ✅ L2 (assisted) | ✅ regex: findall, search + group, `\d+` / `\w+`, None check, whole log (assisted) · ✅ `Counter` (assisted) · ✅ `defaultdict` · ✅ itertools (`chain`, `islice`) · ✅ functools (`lru_cache`) · ✅ task: log report (read, count errors, group times) | regrex_basics, log_report |
| 13 | `asyncio` basics | L2 | ✅ L2 (assisted) | ✅ `async def` / `await` · ✅ `asyncio.gather`, jobs in a list + `gather(*jobs)` · ✅ 20 users at once with one shared `AsyncClient` · ⬜ cold redo in reviews | asyncio_basics |
| 14 | Debugging: `pdb`, tracebacks | L3 | 🟡 L2 (assisted) | ✅ reading a traceback (last line, file:line) · ✅ breakpoints in VS Code · ✅ fix 5 broken scripts · ✅ `breakpoint()` / `pdb` (`p`, `c`) · ✅ Continue / Step Over / Step Into (re-checked 12-31) · ⬜ L3 gate | debug_basics |

**Block 0 project (after topic 14):** four small CLIs (CSV cleaner → JSON report → API client with cache → log analyser), the best two merged into package `mytools/` with `main.py`, README and 3 tests, and **one deployed live**.
Progress: ✅ 1 CSV cleaner + 3 tests (`csv_cleaner/`, 2027-01-02, some code given) · ⬜ 2 JSON report · ⬜ 3 API client with cache · ⬜ 4 log analyser · ⬜ `mytools/` · ⬜ deploy
**Block 0 is done when:** I write a 150-line script from a blank file, explain every line, and it survives bad input. All 14 rows ✅.

**Order from here:** 6 `pyproject.toml` → 8 type hints + dataclasses → 9 pytest → 10 logging → 11 httpx deeper → 12 re/collections → 13 asyncio → 14 pdb → project → L3 gate.
