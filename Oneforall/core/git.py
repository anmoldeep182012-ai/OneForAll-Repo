from git import Repo
from git.exc import InvalidGitRepositoryError

from ..logging import LOGGER


def git():
    """Detect a host Git checkout without mutating or fetching at import time."""
    try:
        Repo(search_parent_directories=True)
    except InvalidGitRepositoryError:
        LOGGER(__name__).warning(
            "Git metadata is unavailable; container deployments update by rebuilding the image."
        )
        return False

    LOGGER(__name__).info("Git checkout detected.")
    return True
