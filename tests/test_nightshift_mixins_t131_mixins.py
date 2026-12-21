import pytest

import textblob as tb


def test_rindex_returns_rightmost_substring_match():
    blob = tb.TextBlob("one fish two fish red fish blue fish")

    assert blob.rindex("fish") == 32


def test_rindex_honors_start_and_end_with_repeated_matches():
    blob = tb.TextBlob("one fish two fish red fish blue fish")

    assert blob.rindex("fish", 9, 27) == 22
    assert blob.rindex("fish", 9, 17) == 13
    assert blob.rindex("fish", 14, 27) == 22


def test_rindex_raises_value_error_when_substring_is_absent():
    blob = tb.TextBlob("one fish two fish red fish blue fish")

    with pytest.raises(ValueError) as excinfo:
        blob.rindex("cat")

    assert str(excinfo.value) == "substring not found"


def test_rindex_raises_value_error_when_substring_is_outside_bounds():
    blob = tb.TextBlob("one fish two fish red fish blue fish")

    with pytest.raises(ValueError) as excinfo:
        blob.rindex("fish", 5, 13)

    assert str(excinfo.value) == "substring not found"