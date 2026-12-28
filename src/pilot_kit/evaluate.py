"""Measure a transcriber on the sample clips. Small and honest, not a benchmark."""

import time
from collections.abc import Callable
from dataclasses import dataclass
from statistics import mean

from pilot_kit.metrics import cer, normalize, wer, wer_ignore_korean_spacing
from pilot_kit.samples import Sample
from pilot_kit.transcriber import Alignment, Transcriber


@dataclass(frozen=True)
class ClipResult:
    sample_id: str
    language: str | None
    text: str
    duration_s: float
    seconds: list[float]
    wer: float
    wer_ko_space: float
    cer: float
    matches_expected: bool  # ignoring case, punctuation and extra spaces
    start_error_ms: float | None  # None when there are no expected words or they differ

    @property
    def speed(self) -> float:
        """Seconds of audio per second of computing, from the mean run."""
        return self.duration_s / mean(self.seconds) if self.seconds and mean(self.seconds) else 0.0


def mean_start_error(alignment: Alignment, expected: list) -> float | None:
    """Mean absolute difference of word start times, only when the words match one to one."""
    if not expected or [w.text for w in alignment.words] != [row[0] for row in expected]:
        return None
    pairs = zip(alignment.words, expected, strict=True)
    return sum(abs(word.start - row[1]) for word, row in pairs) / len(expected)


def evaluate(
    transcriber: Transcriber,
    samples: list[Sample],
    runs: int = 3,
    clock: Callable[[], float] = time.perf_counter,
    *,
    skip_align: bool = False,
) -> list[ClipResult]:
    """Transcribe every clip `runs` times after one warm-up call, then align it if requested."""
    if samples:
        transcriber.transcribe([samples[0].path], samples[0].language)
    results = []
    for sample in samples:
        seconds, text = [], ""
        for _ in range(runs):
            started = clock()
            text = transcriber.transcribe([sample.path], sample.language)[0]
            seconds.append(clock() - started)
        error = None
        if not skip_align and sample.language is not None:
            error = mean_start_error(
                transcriber.align(sample.path, sample.language), sample.expected_words()
            )
        results.append(
            ClipResult(
                sample_id=sample.sample_id,
                language=sample.language,
                text=text,
                duration_s=sample.duration_s,
                seconds=seconds,
                wer=wer(sample.reference, text),
                wer_ko_space=wer_ignore_korean_spacing(sample.reference, text),
                cer=cer(sample.reference, text),
                matches_expected=normalize(text) == normalize(sample.expected()),
                start_error_ms=None if error is None else error * 1000,
            )
        )
    return results


def markdown_table(results: list[ClipResult]) -> str:
    columns = [
        "clip",
        "audio",
        "seconds, mean (min to max)",
        "speed",
        "WER",
        "WER (no ko space)",
        "CER",
        "matches expected",
        "word start difference",
    ]
    lines = [f"| {' | '.join(columns)} |", f"|{' --- |' * len(columns)}"]
    for r in results:
        start = "n/a" if r.start_error_ms is None else f"{r.start_error_ms:.0f} ms"
        lines.append(
            f"| {r.sample_id} | {r.duration_s:.1f} s "
            f"| {mean(r.seconds):.2f} ({min(r.seconds):.2f} to {max(r.seconds):.2f}) "
            f"| {r.speed:.1f}x | {r.wer:.1%} | {r.wer_ko_space:.1%} | {r.cer:.1%} "
            f"| {'yes' if r.matches_expected else 'no'} | {start} |"
        )
    return "\n".join(lines)
