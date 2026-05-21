import logging


def setup_logger(
    logger_name,
    log_file
):

    logger = logging.getLogger(logger_name)

    if not logger.handlers:

        handler = logging.FileHandler(log_file)

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)

        logger.addHandler(handler)

        logger.setLevel(logging.INFO)

    return logger