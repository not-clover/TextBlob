import pytest

from textblob._text import find_tokens


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Wait... What?", ["Wait ...", "What ?"]),
        ("Wait.... What?", ["Wait ...", "What ?"]),
        ("Wait..... What?", ["Wait ...", "What ?"]),
        ("Wait.. What?", ["Wait . .", "What ?"]),
    ],
)
def test_find_tokens_handles_trailing_ellipses_and_periods(text, expected):
    assert find_tokens(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("T. De Smedt arrived.", ["T. De Smedt arrived ."]),
        ("U.S. policy changed.", ["U.S. policy changed ."]),
        ("Mrs. Smith arrived.", ["Mrs. Smith arrived ."]),
        ("Use e.g. this example.", ["Use e.g. this example ."]),
    ],
)
def test_find_tokens_preserves_abbreviations(text, expected):
    assert find_tokens(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ('He said "Hello."', ['He said " Hello .', '"']),
        ("He said 'Hello.'", ["He said ' Hello .", "'"]),
    ],
)
def test_find_tokens_stops_ascii_quote_consumption_on_even_count(text, expected):
    assert find_tokens(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("He said “Hello.”", ["He said “ Hello . ”"]),
        ("He said ‘Hello.’", ["He said ‘ Hello . ’"]),
    ],
)
def test_find_tokens_consumes_balanced_curly_quotes(text, expected):
    assert find_tokens(text) == expected


def test_find_tokens_does_not_consume_quote_after_balanced_quotes():
    assert find_tokens('He said "Hello". "Goodbye."') == [
        'He said " Hello " .',
        '" Goodbye .',
        '"',
    ]