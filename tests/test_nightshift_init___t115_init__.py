"""Tests for the convenience sentiment helpers in textblob.en."""

from unittest.mock import Mock

import pytest

from textblob import en


@pytest.fixture
def sentiment():
    analyzer = Mock(return_value=(0.75, 0.25))
    return analyzer


@pytest.fixture
def patched_sentiment(monkeypatch, sentiment):
    monkeypatch.setattr(en, "sentiment", sentiment)
    return sentiment


def test_polarity_returns_first_sentiment_element(patched_sentiment):
    assert en.polarity("A sentence.") == 0.75
    patched_sentiment.assert_called_once_with("A sentence.")


def test_subjectivity_returns_second_sentiment_element(patched_sentiment):
    assert en.subjectivity("A sentence.") == 0.25
    patched_sentiment.assert_called_once_with("A sentence.")


@pytest.mark.parametrize(
    ("helper", "expected"),
    [(en.polarity, 0.75), (en.subjectivity, 0.25)],
)
def test_sentiment_helpers_stringify_non_string_input(
    monkeypatch, helper, expected
):
    analyzer = Mock(return_value=(0.75, 0.25))
    monkeypatch.setattr(en, "sentiment", analyzer)

    class TextInput:
        def __str__(self):
            return "converted to text"

    assert helper(TextInput()) == expected
    analyzer.assert_called_once_with("converted to text")


@pytest.mark.parametrize(
    ("helper", "expected"),
    [(en.polarity, 0.75), (en.subjectivity, 0.25)],
)
def test_sentiment_helpers_forward_keyword_arguments(
    patched_sentiment, helper, expected
):
    weight = lambda words: 2

    assert helper("A sentence.", negation=False, weight=weight) == expected
    patched_sentiment.assert_called_once_with(
        "A sentence.", negation=False, weight=weight
    )


def test_positive_uses_inclusive_custom_threshold(monkeypatch):
    analyzer = Mock(return_value=(0.5, 0.9))
    monkeypatch.setattr(en, "sentiment", analyzer)

    assert en.positive("Exactly at the threshold.", threshold=0.5) is True
    analyzer.assert_called_once_with("Exactly at the threshold.")


def test_positive_is_false_below_threshold(monkeypatch):
    monkeypatch.setattr(en, "sentiment", Mock(return_value=(0.49, 0.9)))

    assert en.positive("Below the threshold.", threshold=0.5) is False


def test_positive_stringifies_input_and_forwards_kwargs(monkeypatch):
    analyzer = Mock(return_value=(0.5, 0.9))
    monkeypatch.setattr(en, "sentiment", analyzer)

    class TextInput:
        def __str__(self):
            return "converted to text"

    assert (
        en.positive(TextInput(), threshold=0.5, negation=False, marker="forwarded")
        is True
    )
    analyzer.assert_called_once_with(
        "converted to text", negation=False, marker="forwarded"
    )


def test_positive_uses_default_threshold(monkeypatch):
    monkeypatch.setattr(en, "sentiment", Mock(return_value=(0.1, 0.0)))

    assert en.positive("At the default threshold.") is True