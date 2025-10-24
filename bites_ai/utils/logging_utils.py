"""
Logging utility module for Bites.ai.

Provides a standardized way to initialize structured, per-module loggers with both console and rotating file handlers.
Logs are JSON-formatted to support downstream parsing and monitoring systems.

Usage:
    from bites_ai.utils.logging_utils import get_logger
    logger = get_logger(__name__)
"""

import logging
import json
from logging.handlers import RotatingFileHandler
from typing import Optional


class JsonFormatter(logging.Formatter):
    """
    Custom JSON formatter for structured logging output.

    Fields included:
        - timestamp: UTC time of the log record
        - level: Logging level name (INFO, ERROR, etc.)
        - logger: Name of the logger/module
        - message: Log message
    """

    def format(self, record: logging.LogRecord) -> str:
        log_record = {
            "timestamp": self.formatTime(record, datefmt="%Y-%m-%dT%H:%M:%S"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)
        return json.dumps(log_record)


def get_logger(name: str, log_file: Optional[str] = "bitesai.log") -> logging.Logger:
    """
    Returns a logger configured with JSON console and file output.

    Args:
        name (str): Name of the logger, typically __name__ of the calling module.
        log_file (Optional[str]): File to store logs in rotating fashion. Default is 'bitesai.log'.

    Returns:
        logging.Logger: Configured logger instance.
    """
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger  # Prevent duplicate handlers if already set

    logger.setLevel(logging.INFO)
    formatter = JsonFormatter()

    # Console handler (for dev use)
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Rotating file handler (for long-term audit and cron-safe logs)
    if log_file:
        file_handler = RotatingFileHandler(
            log_file, maxBytes=5_000_000, backupCount=3, encoding="utf-8"
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
