import logging
import os


def get_logger():

    log_dir = "logs"

    os.makedirs(log_dir, exist_ok=True)

    logger = logging.getLogger("GUVI_Automation")

    logger.setLevel(logging.INFO)

    if not logger.handlers:

        file_handler = logging.FileHandler(
            "logs/execution.log"
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger