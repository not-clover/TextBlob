import pytest

from textblob.blob import BaseBlob, TextBlob, WordList


class TokenizationForbiddenBlob(BaseBlob):
    """A BaseBlob whose word tokenization must never be reached."""

    @property
    def words(self):
        raise AssertionError("words must not be accessed when n <= 0")


def test_ngrams_returns_empty_list_for_zero():
    blob = BaseBlob("A simple sentence.")

    result = blob.ngrams(n=0)

    assert result == []
    assert isinstance(result, list)


def test_ngrams_returns_empty_list_for_negative_n():
    blob = TextBlob("A simple sentence.")

    result = blob.ngrams(n=-1)

    assert result == []
    assert isinstance(result, list)


def test_ngrams_nonpositive_does_not_attempt_tokenization():
    blob = TokenizationForbiddenBlob("I am eating a pizza.")

    assert blob.ngrams(n=0) == []
    assert blob.ngrams(n=-1) == []


def test_ngrams_positive_still_tokenizes_and_builds_grams():
    blob = TokenizationForbiddenBlob("I am eating a pizza.")

    with pytest.raises(AssertionError, match="words must not be accessed"):
        blob.ngrams(n=1)


def test_ngrams_positive_n_returns_expected_word_lists():
    blob = TextBlob("I am eating a pizza.")

    assert blob.ngrams(n=2) == [
        WordList(("I", "am")),
        WordList(("am", "eating")),
        WordList(("eating", "a")),
        WordList(("a", "pizza")),
    ]