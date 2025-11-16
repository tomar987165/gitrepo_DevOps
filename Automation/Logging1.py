import logging

logging.basicConfig(
    filename="app.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s", #format="%(asctime)s - %(levelname)s - %(message)s", for datetime/leve and message.
    level=logging.DEBUG
)


logging.debug("Checking bean grinder RPMs")
logging.info("Oreder #123 Completed")

#Bydefault Level is warning for log.
logging.warning("Low milk suplly")
logging.error("Coffee machine malfucntion")
logging.critical("Power outage ! closing shop")