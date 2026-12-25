"""Word and character error rates for quick comparisons (not a benchmark)."""

import unicodedata
from collections.abc import Sequence


def normalize(text: str) -> str:
    """Lowercase, drop punctuation and collapse whitespace."""
    folded = unicodedata.normalize("NFKC", text).lower()
    kept = "".join(" " if unicodedata.category(c).startswith("P") else c for c in folded)
    return " ".join(kept.split())


def edit_distance(a: Sequence, b: Sequence) -> int:
    previous = list(range(len(b) + 1))
    for i, left in enumerate(a, start=1):
        current = [i]
        for j, right in enumerate(b, start=1):
            current.append(
                min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (left != right))
            )
        previous = current
    return previous[-1]


def error_rate(reference: Sequence, hypothesis: Sequence) -> float:
    if not reference:
        return 0.0 if not hypothesis else 1.0
    return edit_distance(reference, hypothesis) / len(reference)


def wer(reference: str, hypothesis: str) -> float:
    return error_rate(normalize(reference).split(), normalize(hypothesis).split())


def cer(reference: str, hypothesis: str) -> float:
    """Ignores spaces, which Korean transcripts often place differently."""
    return error_rate(normalize(reference).replace(" ", ""), normalize(hypothesis).replace(" ", ""))
