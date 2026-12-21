import pytest

from textblob._text import find_tokens


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Wait... What?", ["Wait ...", "What ?"]),
        ("Wait... What?!", ["Wait ...", "What ? !"]),
        ("Wait....", ["Wait ..."]),
        ("Wait.....", ["Wait ..."]),
        ("Wait......", ["Wait ..."]),
    ],
)
def test_find_tokens_splits_trailing_ellipses_and_extra_periods(text, expected):
    assert find_tokens(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Use etc. in a sentence.", ["Use etc. in a sentence ."]),
        ("T. De Smedt wrote this.", ["T. De Smedt wrote this ."]),
        ("The U.S. economy grew.", ["The U.S. economy grew ."]),
        ("Mrs. Smith went home.", ["Mrs. Smith went home ."]),
    ],
)
def test_find_tokens_keeps_abbreviations_intact(text, expected):
    assert find_tokens(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('He said "Hello."', ['He said " Hello .', '"']),
        ('He said "Hello." Then left.', ['He said " Hello .', '" Then left .']),
        ('He said "Hi". "Next"', ['He said " Hi " .', '" Next "']),
        ('"Hello." She left.', ['" Hello .', '" She left .']),
        ('He said "Hello."""', ['He said " Hello .', '" " "']),
        ("He said “Hello.”", ["He said “ Hello . ”"]),
        ("“Hello.” She left.", ["“ Hello . ”", "She left ."]),
        ('He said “Hello.”"', ['He said “ Hello . ”', '"']),
    ],
)
def test_find_tokens_quote_runs_around_sentence_endings(text, expected):
    assert find_tokens(text) == expected