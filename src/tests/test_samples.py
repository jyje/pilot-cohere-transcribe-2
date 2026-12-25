import json
from pathlib import Path

from pilot_kit.samples import load_samples


def test_english_comes_before_korean_and_others_are_skipped(tmp_path):
    rows = [
        {
            "sample_id": f"{code}-1",
            "language": code,
            "audio": f"audio/{code}.wav",
            "duration_s": 1.0,
            "reference": "r",
            "outputs": {"verbatim": {"transcript": code, "words": []}},
        }
        for code in ("ko", "fr", "en")
    ]
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "samples.json").write_text(json.dumps({"samples": rows}))

    samples = load_samples(tmp_path)

    assert [s.language for s in samples] == ["en", "ko"]
    assert samples[1].expected() == "ko"
    assert samples[1].path == tmp_path / "tests" / "audio" / "ko.wav"


def test_fleurs_clips_are_public_samples_with_reference_only():
    from pilot_kit.samples import load_fleurs, load_set

    samples = load_fleurs()

    assert [s.language for s in samples] == ["en"] * 3 + ["ko"] * 3
    assert all(s.path.is_file() and s.reference and not s.outputs for s in samples)
    assert samples[0].expected() == samples[0].reference
    assert samples[0].expected_words() == []
    assert load_set("fleurs", Path("unused")) == samples
