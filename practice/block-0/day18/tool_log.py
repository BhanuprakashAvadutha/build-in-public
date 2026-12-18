import logging


def report(name: str, seconds: float, ok: bool) -> str:
    if ok == False:
        logging.error(f"{name} is failed")
        return "failed"
    if seconds > 3:
        logging.warning(f"{name} is running slow")
        return "slow"
    if ok == True:
        logging.info(f"{name} is success")
        return "success"
