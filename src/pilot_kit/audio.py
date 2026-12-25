"""Build test audio: join clips for long-audio runs, synthesize filler speech on macOS."""

import shutil
import subprocess
from collections.abc import Sequence
from pathlib import Path

SAMPLE_RATE = 16_000
# Text with fillers, to see what the clean transcript mode removes. (voice, text)
FILLER_SPEECH = {
    "en": ("Samantha", "Um, so, I think, uh, we should, um, ship it on Friday, you know."),
    "ko": ("Yuna", "음, 그러니까, 어, 우리는, 음, 금요일에 배포하는 게, 어, 좋겠습니다."),
}


def concatenate(paths: Sequence[Path], destination: Path, gap_s: float = 0.5) -> float:
    """Join 16 kHz mono files with silence between them. Returns the length in seconds."""
    import numpy as np
    import soundfile as sf

    parts: list = []
    gap = np.zeros(int(gap_s * SAMPLE_RATE), dtype="float32")
    for path in paths:
        data, rate = sf.read(path, dtype="float32")
        if rate != SAMPLE_RATE or data.ndim != 1:
            raise ValueError(f"{path} is not 16 kHz mono")
        parts += [data, gap]
    if not parts:
        raise ValueError("nothing to concatenate")
    joined = np.concatenate(parts[:-1])
    sf.write(destination, joined, SAMPLE_RATE)
    return len(joined) / SAMPLE_RATE


def can_synthesize() -> bool:
    return shutil.which("say") is not None


def synthesize(language: str, destination: Path) -> Path:
    """Speak the filler sentence with the macOS `say` command."""
    voice, text = FILLER_SPEECH[language]
    subprocess.run(
        ["say", "-v", voice, "-o", str(destination), f"--data-format=LEI16@{SAMPLE_RATE}", text],
        check=True,
    )
    return destination
