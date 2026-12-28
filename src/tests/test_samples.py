import json
from pathlib import Path

import pytest

from pilot_kit.samples import load_manifest, load_samples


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


def test_load_manifest_reads_relative_audio_and_infers_duration(tmp_path):
    import numpy as np
    import soundfile as sf

    clip = tmp_path / "meeting.wav"
    sf.write(clip, np.zeros(16_000, dtype="float32"), 16_000)
    manifest = tmp_path / "manifest.json"
    manifest.write_text(
        json.dumps(
            {"samples": [{"audio": "meeting.wav", "reference": "hello world", "language": "en"}]}
        )
    )

    samples = load_manifest(manifest)

    assert len(samples) == 1
    assert samples[0].sample_id == "meeting"
    assert samples[0].language == "en"
    assert samples[0].duration_s == pytest.approx(1.0)
    assert samples[0].path == clip.resolve()


def test_load_manifest_supports_list_payload_and_errors_on_missing_audio(tmp_path):
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([{"audio": "missing.wav", "reference": "hi"}]))
    with pytest.raises(FileNotFoundError, match=r"missing\.wav"):
        load_manifest(manifest)

    manifest.write_text(json.dumps({"unexpected": True}))
    with pytest.raises(TypeError, match="list"):
        load_manifest(manifest)
