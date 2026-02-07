from __future__ import annotations

from rich.logging import RichHandler
import logging


def setup_logger() -> logging.Logger:
    logger = logging.getLogger("mia")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = RichHandler(rich_tracebacks=True, markup=True)
        formatter = logging.Formatter("%(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
