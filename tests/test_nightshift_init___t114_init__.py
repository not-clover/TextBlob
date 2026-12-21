import pytest

import textblob.en as en

POLARITY = 0.25
SUBJECTIVITY = 0.75

ACCESSOR_CASES = [
    pytest.param(en.polarity, POLARITY, id="polarity"),
    pytest.param(en.subjectivity, SUBJECTIVITY, id="subjectivity"),
]


@pytest.fixture
def sentiment_calls(monkeypatch):
    calls = []

    def fake_sentiment(text, **kwargs):
        calls.append((text, kwargs))
        return POLARITY, SUBJECTIVITY

    monkeypatch.setattr(en, "sentiment", fake_sentiment)
    return calls


@pytest.mark.parametrize(("function", "expected"), ACCESSOR_CASES)
def test_sentiment_accessors_select_the_correct_element(
    sentiment_calls, function, expected
):
    assert function("input text") == expected
    assert sentiment_calls == [("input text", {})]


@pytest.mark.parametrize(("function", "expected"), ACCESSOR_CASES)
def test_sentiment_accessors_stringify_non_string_input(
    sentiment_calls, function, expected
):
    class Stringable:
        def __str__(self):
            return "converted text"

    assert function(Stringable()) == expected
    assert sentiment_calls == [("converted text", {})]


@pytest.mark.parametrize(("function", "expected"), ACCESSOR_CASES)
def test_sentiment_accessors_forward_kwargs(sentiment_calls, function, expected):
    assert function("input text", language="en", custom_option=42) == expected
    assert sentiment_calls == [
        ("input text", {"language": "en", "custom_option": 42})
    ]


def test_positive_uses_greater_than_or_equal_to_custom_threshold(sentiment_calls):
    assert en.positive("input text", threshold=POLARITY) is True
    assert en.positive("input text", threshold=POLARITY + 0.01) is False
    assert sentiment_calls == [("input text", {}), ("input text", {})]


def test_positive_stringifies_input_and_forwards_kwargs(sentiment_calls):
    assert en.positive(12345, threshold=0.2, custom_option="value") is True
    assert sentiment_calls == [("12345", {"custom_option": "value"})]