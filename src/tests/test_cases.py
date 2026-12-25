import pytest

from case05_cohere_api.main import build_fields
from pilot_kit.evaluate import mean_start_error
from pilot_kit.transcriber import Alignment, Word, pick_device, pick_dtype


@pytest.mark.parametrize(
    ("cuda", "mps", "expected"),
    [(True, True, "cuda"), (False, True, "mps"), (False, False, "cpu")],
)
def test_device_order(cuda, mps, expected):
    assert pick_device(None, cuda=cuda, mps=mps) == expected


def test_environment_overrides_device_and_dtype():
    assert pick_device("cpu", cuda=True, mps=True) == "cpu"
    assert pick_dtype("float16", "cpu") == "float16"
    assert pick_dtype(None, "cpu") == "float32"
    assert pick_dtype(None, "mps") == "bfloat16"


def test_start_error_needs_matching_words():
    alignment = Alignment("a b", [Word("a", 0.10, 0.2), Word("b", 0.50, 0.6)])
    assert mean_start_error(alignment, [["a", 0.12, 0.2], ["b", 0.50, 0.6]]) == pytest.approx(0.01)
    assert mean_start_error(alignment, [["a", 0.12, 0.2]]) is None


def test_api_language_defaults_to_auto():
    assert build_fields(None)["language"] == "auto"
    assert build_fields("ko")["language"] == "ko"
