from pilot_kit.metrics import cer, normalize, wer


def test_case_and_punctuation_do_not_count():
    assert normalize("Hello,  World.") == "hello world"
    assert wer("hello world", "Hello, world!") == 0.0


def test_one_wrong_word_of_four():
    assert wer("a b c d", "a b x d") == 0.25


def test_korean_spacing_counts_for_words_but_not_characters():
    assert wer("남아있는 공연", "남아 있는 공연") > 0
    assert cer("남아있는 공연", "남아 있는 공연") == 0.0


def test_empty_reference():
    assert wer("", "") == 0.0
    assert wer("", "noise") == 1.0
