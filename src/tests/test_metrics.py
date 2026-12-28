from pilot_kit.metrics import cer, normalize, wer, wer_ignore_korean_spacing


def test_case_and_punctuation_do_not_count():
    assert normalize("Hello,  World.") == "hello world"
    assert wer("hello world", "Hello, world!") == 0.0


def test_one_wrong_word_of_four():
    assert wer("a b c d", "a b x d") == 0.25


def test_korean_spacing_counts_for_words_but_not_characters():
    assert wer("남아있는 공연", "남아 있는 공연") > 0
    assert cer("남아있는 공연", "남아 있는 공연") == 0.0


def test_wer_ignore_korean_spacing_handles_korean_mixed_and_english():
    assert wer_ignore_korean_spacing("남아있는 공연", "남아 있는 공연") == 0.0
    assert wer_ignore_korean_spacing("남아 있는 공연", "남아있는 공연") == 0.0
    assert wer_ignore_korean_spacing("가나다 라마", "가나 다라마") == 0.0
    assert wer_ignore_korean_spacing("AI 모델은 좋다", "AI 모델 은 좋다") == 0.0
    assert wer_ignore_korean_spacing("AI 모델은 좋다", "AI모델은 좋다") == 0.0
    assert wer_ignore_korean_spacing("남아있는 공연", "남아 있은 공연") == 0.5
    assert wer_ignore_korean_spacing("남아있는 공연", "남아있는 공원") == 0.5
    # Non-Hangul spacing differences still count.
    assert wer_ignore_korean_spacing("hello world", "helloworld") == 1.0
    assert wer_ignore_korean_spacing("", "") == 0.0
    assert wer_ignore_korean_spacing("", "noise") == 1.0
    assert wer_ignore_korean_spacing("남아있는 공연", "") == 1.0


def test_empty_reference():
    assert wer("", "") == 0.0
    assert wer("", "noise") == 1.0
