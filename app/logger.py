import logging
import os
from logging.handlers import RotatingFileHandler


def set_logger():
    os.makedirs("logs", exist_ok=True)

    file_handler = RotatingFileHandler(
        "logs/app.log",
        maxBytes=10240,
        backupCount=5
    )

    file_handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)

    return file_handler
    #os.makedirs("logs", exist_ok=True)

    #logging.basicConfig(
        #filename="logs/app.log",
        #level=logging.INFO,
        #format="%(asctime)s - %(levelname)s - %(message)s"#)