"""Repository paths and the root .env file."""

from pathlib import Path

from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]


def load_env() -> None:
    """Load the repo-root .env without overriding variables already set."""
    load_dotenv(REPO_ROOT / ".env")
