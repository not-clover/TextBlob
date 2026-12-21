"""Tests for the module-level sentiment helpers in :mod:`textblob.en`."""

from unittest import mock

import pytest

from textblob import en


@pytest.fixture
def sentiment_mock():
    with mock.patch.object(en, "sentiment") as mocked:
        yield mocked


class TestPolarity:
    def test_returns_polarity_element(self, sentiment_mock):
        sentiment_mock.return_value = (0.25, 0.75)

        assert en.polarity("A sentence.") == 0.25
        sentiment_mock.assert_called_once_with("A sentence.")

    def test_non_string_input_is_stringified(self, sentiment_mock):
        sentiment_mock.return_value = (-0.5, 0.4)

        assert en.polarity(12345) == -0.5
        sentiment_mock.assert_called_once_with("12345")

    def test_forwards_kwargs(self, sentiment_mock):
        sentiment_mock.return_value = (0.1, 0.2)

        assert en.polarity("A sentence.", custom="value", count=2) == 0.1
        sentiment_mock.assert_called_once_with(
            "A sentence.", custom="value", count=2
        )


class TestSubjectivity:
    def test_returns_subjectivity_element(self, sentiment_mock):
        sentiment_mock.return_value = (0.25, 0.75)

        assert en.subjectivity("A sentence.") == 0.75
        sentiment_mock.assert_called_once_with("A sentence.")

    def test_non_string_input_is_stringified(self, sentiment_mock):
        sentiment_mock.return_value = (-0.5, 0.4)

        assert en.subjectivity(3.5) == 0.4
        sentiment_mock.assert_called_once_with("3.5")

    def test_forwards_kwargs(self, sentiment_mock):
        sentiment_mock.return_value = (0.1, 0.2)

        assert en.subjectivity("A sentence.", custom="value", count=2) == 0.2
        sentiment_mock.assert_called_once_with(
            "A sentence.", custom="value", count=2
        )


class TestPositive:
    def test_polarity_above_threshold_is_positive(self, sentiment_mock):
        sentiment_mock.return_value = (0.6, 0.9)

        assert en.positive("A sentence.", threshold=0.5) is True

    def test_polarity_below_threshold_is_not_positive(self, sentiment_mock):
        sentiment_mock.return_value = (0.4, 0.9)

        assert en.positive("A sentence.", threshold=0.5) is False

    def test_polarity_equal_to_threshold_is_positive(self, sentiment_mock):
        sentiment_mock.return_value = (0.25, 0.5)

        assert en.positive("A sentence.", threshold=0.25) is True
        sentiment_mock.assert_called_once_with("A sentence.")

    def test_polarity_equal_to_default_threshold_is_positive(self, sentiment_mock):
        sentiment_mock.return_value = (0.1, 0.5)

        assert en.positive("A sentence.") is True

    def test_non_string_input_is_stringified(self, sentiment_mock):
        sentiment_mock.return_value = (0.5, 0.5)

        assert en.positive(42, threshold=0.5) is True
        sentiment_mock.assert_called_once_with("42")

    def test_forwards_kwargs_but_not_threshold(self, sentiment_mock):
        sentiment_mock.return_value = (0.5, 0.5)

        assert en.positive("A sentence.", threshold=0.3, custom="value") is True
        sentiment_mock.assert_called_once_with("A sentence.", custom="value")