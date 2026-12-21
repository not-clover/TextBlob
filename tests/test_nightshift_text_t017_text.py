import pytest

from textblob._text import find_tokens


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Wait...", ["Wait ..."]),
        ("Wait....", ["Wait ..."]),
        ("Wait..... Next.", ["Wait ...", "Next ."]),
        ("Really...?! Next.", ["Really ... ? !", "Next ."]),
    ],
)
def test_find_tokens_handles_trailing_ellipses_and_extra_periods(text, expected):
    assert find_tokens(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("T. De Smedt left.", ["T. De Smedt left ."]),
        ("U.S. policy changed.", ["U.S. policy changed ."]),
        ("Dr. Who left.", ["Dr. Who left ."]),
    ],
)
def test_find_tokens_matches_each_abbreviation_regex(text, expected):
    assert find_tokens(text, abbreviations=set()) == expected


def test_find_tokens_uses_abbreviation_lexicon():
    assert find_tokens("Use tools etc. Next.") == ["Use tools etc. Next ."]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('He said "Hello." Then left.', ['He said " Hello .', '" Then left .']),
        ("He said 'Hello!' Then left.", ["He said ' Hello !", "' Then left ."]),
        ('He said "Hello...?!"', ['He said " Hello ... ? !', '"']),
    ],
)
def test_find_tokens_handles_quote_runs_at_sentence_endings(text, expected):
    assert find_tokens(text) == expected


def test_find_tokens_even_quote_count_stops_consumption():
    assert find_tokens('Hello. "Next sentence."') == [
        "Hello .",
        '" Next sentence .',
        '"',
    ]