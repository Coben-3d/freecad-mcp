"""
Logging utilities for FreeCAD MCP Server.

Provides centralized logging configuration with file and console handlers.
"""

import logging
from pathlib import Path
from typing import Optional


def setup_logger(
    log_file: Optional[Path] = None,
    log_level: str = "INFO",
    console_level: str = "INFO"
) -> logging.Logger:
    """
    Set up logging configuration for the MCP server.

    Args:
        log_file: Path to log file (creates parent directories if needed)
        log_level: Logging level for file handler (DEBUG, INFO, WARNING, ERROR)
        console_level: Logging level for console handler

    Returns:
        logging.Logger: Configured root logger
    """
    # Get root logger
    root_logger = logging.getLogger()

    # Clear existing handlers to avoid duplicates
    root_logger.handlers.clear()

    # Set root logger level to DEBUG to allow all handlers to filter
    root_logger.setLevel(logging.DEBUG)

    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(getattr(logging, console_level.upper()))
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    # File handler (if log_file provided)
    if log_file:
        log_path = Path(log_file).expanduser().resolve()

        # Create parent directories
        log_path.parent.mkdir(parents=True, exist_ok=True)

        file_handler = logging.FileHandler(log_path)
        file_handler.setLevel(getattr(logging, log_level.upper()))
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)

        root_logger.info(f"Logging to file: {log_path}")

    return root_logger


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance with the given name.

    Args:
        name: Logger name (typically __name__)

    Returns:
        logging.Logger: Logger instance
    """
    return logging.getLogger(name)
