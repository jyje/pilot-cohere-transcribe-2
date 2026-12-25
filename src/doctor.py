"""Diagnostics: Python, torch device, the cloned model and the optional API key.

Usage: uv run python doctor.py
"""

import os
import platform
import sys

from pilot_kit.env import load_env
from pilot_kit.model import ModelNotReadyError, require_model
from pilot_kit.samples import load_samples
from pilot_kit.transcriber import pick_device, pick_dtype


def main() -> int:
    load_env()
    import torch
    import transformers

    print(f"python       {platform.python_version()}")
    print(f"torch        {torch.__version__}")
    print(f"transformers {transformers.__version__}")
    device = pick_device(
        os.getenv("TRANSCRIBE_DEVICE"),
        cuda=torch.cuda.is_available(),
        mps=torch.backends.mps.is_available(),
    )
    print(f"device       {device} ({pick_dtype(os.getenv('TRANSCRIBE_DTYPE'), device)})")
    key = "set" if os.getenv("CO_API_KEY") else "not set (only case05 needs it)"
    print(f"CO_API_KEY   {key}")
    try:
        path = require_model()
    except ModelNotReadyError as error:
        print(f"[FAIL] {error}")
        return 1
    print(f"[PASS] model {path}")
    print(f"[PASS] {len(load_samples(path))} English and Korean sample clips")
    return 0


if __name__ == "__main__":
    sys.exit(main())
