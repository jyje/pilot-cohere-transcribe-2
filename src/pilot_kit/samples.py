"""Sample clips: from the model repository (with expected outputs) and public FLEURS clips."""

import json
from dataclasses import dataclass
from pathlib import Path

LANGUAGES = ("en", "ko")  # order matters: English first, then Korean
SAMPLE_SETS = ("model", "fleurs", "all")
FLEURS_DIR = Path(__file__).resolve().parent.parent / "samples" / "fleurs"


@dataclass(frozen=True)
class Sample:
    sample_id: str
    language: str | None  # None only for your own file without --language
    path: Path
    duration_s: float
    reference: str
    outputs: dict

    def expected(self, mode: str = "verbatim") -> str:
        """The model repository's output, or the reference text for clips without outputs."""
        return self.outputs[mode]["transcript"] if self.outputs else self.reference

    def expected_words(self, mode: str = "verbatim") -> list:
        return self.outputs[mode]["words"] if self.outputs else []


def load_samples(model_path: Path, languages: tuple[str, ...] = LANGUAGES) -> list[Sample]:
    tests = model_path / "tests"
    rows = json.loads((tests / "samples.json").read_text(encoding="utf-8"))["samples"]
    samples = [
        Sample(
            sample_id=row["sample_id"],
            language=row["language"],
            path=tests / row["audio"],
            duration_s=row["duration_s"],
            reference=row["reference"],
            outputs=row["outputs"],
        )
        for row in rows
        if row["language"] in languages
    ]
    return sorted(samples, key=lambda s: (languages.index(s.language or ""), s.sample_id))


def load_fleurs(root: Path = FLEURS_DIR, languages: tuple[str, ...] = LANGUAGES) -> list[Sample]:
    """Public FLEURS test clips (CC BY 4.0) kept in `src/samples/fleurs/`, reference text only."""
    rows = json.loads((root / "samples.json").read_text(encoding="utf-8"))["samples"]
    samples = [
        Sample(
            sample_id=row["sample_id"],
            language=row["language"],
            path=root / row["audio"],
            duration_s=row["duration_s"],
            reference=row["reference"],
            outputs={},
        )
        for row in rows
        if row["language"] in languages
    ]
    return sorted(samples, key=lambda s: (languages.index(s.language or ""), s.sample_id))


def load_set(name: str, model_path: Path) -> list[Sample]:
    """`model`: clips from the model repository, `fleurs`: public clips, `all`: both."""
    if name not in SAMPLE_SETS:
        raise ValueError(f"unknown sample set {name!r}, choose from {SAMPLE_SETS}")
    samples = load_samples(model_path) if name in ("model", "all") else []
    return samples + (load_fleurs() if name in ("fleurs", "all") else [])
