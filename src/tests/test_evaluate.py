from pathlib import Path

import pytest

from pilot_kit.audio import concatenate
from pilot_kit.evaluate import evaluate, markdown_table
from pilot_kit.model import model_dir
from pilot_kit.samples import Sample
from pilot_kit.transcriber import Alignment, Word


class FakeTranscriber:
    def __init__(self) -> None:
        self.calls = 0

    def transcribe(self, audio, language, mode="verbatim"):
        self.calls += 1
        return ["Hello, world."]

    def align(self, audio, language, mode="verbatim"):
        return Alignment("Hello, world.", [Word("Hello,", 0.1, 0.5), Word("world.", 0.6, 1.0)])

    def force_align(self, audio, text, language, mode="verbatim"):
        return Alignment(text, [Word(w, 0.1, 0.5) for w in text.split()])


def sample(words: list) -> Sample:
    outputs = {"verbatim": {"transcript": "hello world", "words": words}}
    return Sample("en-1", "en", Path("en.wav"), 4.0, "hello world", outputs)


def test_evaluate_warms_up_then_repeats_and_scores():
    ticks = iter(range(100))
    fake = FakeTranscriber()

    result = evaluate(
        fake, [sample([["Hello,", 0.1, 0.5], ["world.", 0.7, 1.0]])], 3, lambda: next(ticks)
    )[0]

    assert fake.calls == 4
    assert result.seconds == [1, 1, 1]
    assert result.speed == 4.0
    assert result.wer == 0.0
    assert result.wer_ko_space == 0.0
    assert result.matches_expected
    assert result.start_error_ms == pytest.approx(50)


def test_evaluate_skips_align_when_requested_or_language_is_none():
    fake = FakeTranscriber()
    auto_sample = Sample("auto-1", None, Path("auto.wav"), 2.0, "hello world", {})

    results = evaluate(fake, [auto_sample], 1, skip_align=True)

    assert results[0].language is None
    assert results[0].start_error_ms is None
    assert "WER (no ko space)" in markdown_table(results)


def test_table_says_when_words_differ():
    results = evaluate(FakeTranscriber(), [sample([["other", 0.0, 1.0]])], 1)
    assert "n/a" in markdown_table(results)


def test_short_names_map_to_model_folders():
    assert model_dir("2b").name == "cohere-transcribe-2.0"
    assert model_dir("nano").name == "cohere-transcribe-2.0-nano"


def test_concatenate_adds_a_gap_between_clips(tmp_path):
    import numpy as np
    import soundfile as sf

    clip = tmp_path / "a.wav"
    sf.write(clip, np.zeros(16_000, dtype="float32"), 16_000)

    assert concatenate([clip, clip], tmp_path / "out.wav", gap_s=0.5) == 2.5
    with pytest.raises(ValueError, match="nothing"):
        concatenate([], tmp_path / "empty.wav")
