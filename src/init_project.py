"""Initialization and project setup utilities."""

import os
from pathlib import Path

# Project root
PROJECT_ROOT = Path(__file__).parent.parent

# Create necessary directories
def ensure_directories():
    """Ensure all necessary directories exist."""
    directories = [
        PROJECT_ROOT / "data" / "cache",
        PROJECT_ROOT / "data" / "samples",
        PROJECT_ROOT / "logs",
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)


# Initialize on import
ensure_directories()
