import logging
from pathlib import Path

here = Path(__file__).parent

here.exists()
logging.basicConfig(level=logging.INFO, filename= here / "agent.log")


logging.warning("search took 4.2 seconds")
logging.error("email tool failed")
logging.debug("checking the tool list")
logging.info("agent started")

