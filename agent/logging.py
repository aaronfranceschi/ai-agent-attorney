"""Logging utilities for the agent."""
import os
from datetime import datetime


def log_info(message: str) -> None:
    """Log an informational message."""
    timestamp = datetime.now().isoformat()
    print(f"[{timestamp}] INFO: {message}")


def log_warning(message: str) -> None:
    """Log a warning message."""
    timestamp = datetime.now().isoformat()
    print(f"[{timestamp}] WARNING: {message}")


def log_error(message: str) -> None:
    """Log an error message."""
    timestamp = datetime.now().isoformat()
    print(f"[{timestamp}] ERROR: {message}")


def log_debug(message: str) -> None:
    """Log a debug message if DEBUG is enabled."""
    if os.getenv("DEBUG", "False").lower() == "true":
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] DEBUG: {message}")
