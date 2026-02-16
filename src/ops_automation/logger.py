"""
Logging configuration module.
"""

import logging


def setup_logger() -> logging.Logger:
    """Configure and return a logger instance."""
    logger = logging.getLogger("ops_automation")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
