"""Locate the model repository cloned under model/."""

import os
from pathlib import Path

from pilot_kit.env import REPO_ROOT

# Short name to folder under model/ (also the hosted API model id).
MODELS = {"nano": "cohere-transcribe-2.0-nano", "2b": "cohere-transcribe-2.0"}
DEFAULT_MODEL = MODELS["nano"]
# A Git LFS pointer is a text file of about 130 bytes, real weights are hundreds of MB.
MIN_WEIGHT_BYTES = 1_000_000


class ModelNotReadyError(RuntimeError):
    """The model folder is missing or holds only Git LFS pointers."""


def model_dir(name: str | None = None) -> Path:
    """A short name from MODELS, a folder under model/ or an absolute path.

    Without a name, TRANSCRIBE_MODEL decides, then the Nano model.
    """
    name = name or os.getenv("TRANSCRIBE_MODEL") or DEFAULT_MODEL
    return REPO_ROOT / "model" / MODELS.get(name, name)


def available_models() -> dict[str, Path]:
    """The short names whose weights are downloaded, smallest first."""
    found = {}
    for short in MODELS:
        try:
            found[short] = require_model(model_dir(short))
        except ModelNotReadyError:
            continue
    return found


def require_model(path: Path | None = None) -> Path:
    path = path or model_dir()
    weights = path / "model.safetensors"
    if not (path / "config.json").is_file() or not weights.is_file():
        raise ModelNotReadyError(
            f"No model at {path}. Clone it into model/ first: see docs/02-model.md"
        )
    if weights.stat().st_size < MIN_WEIGHT_BYTES:
        raise ModelNotReadyError(
            f"{weights} is a Git LFS pointer. "
            f"Run 'git lfs install --local && git lfs pull' in {path}"
        )
    return path
