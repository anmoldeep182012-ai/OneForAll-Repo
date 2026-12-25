import os
from pathlib import Path

from ..logging import LOGGER


def dirr():
    """Create bot-owned working directories without deleting user files."""
    for name in ("downloads", "cache", "playback"):
        Path(name).mkdir(parents=True, exist_ok=True)

    LOGGER(__name__).info("Working directories ready.")
