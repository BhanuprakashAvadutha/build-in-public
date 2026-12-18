import logging
from pathlib import Path
from tool_log import report

here = Path(__file__).parent
logging.basicConfig(level=logging.INFO, filename=here / "agent.log", format="%(asctime)s %(message)s", datefmt="%H:%M:%S")
print(report("email", 0.8, False))
print(report("read", 4.5, True))
print(report("search", 1.2, True))