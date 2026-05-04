"""Logging setup for attackstack."""

from __future__ import annotations

import logging


def configure_logging(verbose: bool = False) -> logging.Logger:
    """Configure and return the package logger."""

    logger = logging.getLogger("attackstack")
    logger.handlers.clear()
    logger.setLevel(logging.DEBUG if verbose else logging.INFO)

    handler = logging.StreamHandler()
    handler.setLevel(logging.DEBUG if verbose else logging.INFO)
    handler.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
    logger.addHandler(handler)
    logger.propagate = False
    return logger
