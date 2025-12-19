import logging


def get_logger(name: str) -> logging.Logger:
    """
    Centralized logger factory.
    Structured logging can be added later.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    return logger
