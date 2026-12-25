from pathlib import Path

import pytest

from pilot_kit.model import MIN_WEIGHT_BYTES, ModelNotReadyError, model_dir, require_model


def write_model(root: Path, weight_bytes: int) -> Path:
    (root / "config.json").write_text("{}")
    with (root / "model.safetensors").open("wb") as handle:
        handle.truncate(weight_bytes)
    return root


def test_default_model_lives_under_model_folder(monkeypatch):
    monkeypatch.delenv("TRANSCRIBE_MODEL", raising=False)
    assert model_dir().parts[-2:] == ("model", "cohere-transcribe-2.0-nano")


def test_missing_model_points_to_the_guide(tmp_path):
    with pytest.raises(ModelNotReadyError, match="02-model"):
        require_model(tmp_path)


def test_lfs_pointer_is_rejected(tmp_path):
    with pytest.raises(ModelNotReadyError, match="git lfs pull"):
        require_model(write_model(tmp_path, 130))


def test_downloaded_model_is_accepted(tmp_path):
    assert require_model(write_model(tmp_path, MIN_WEIGHT_BYTES)) == tmp_path
