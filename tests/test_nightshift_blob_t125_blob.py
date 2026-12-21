"""Tests for WordList's legacy ``list.__getslice__`` compatibility path."""

import pytest

import textblob as tb


class LegacyListGetSlice:
    """Provide the ``list.__getslice__`` API that Python 3 removed."""

    def __getslice__(self, i, j):
        return list.__getitem__(self, slice(i, j))


class LegacyWordList(tb.WordList, LegacyListGetSlice):
    """A WordList whose parent chain emulates Python 2's list type."""


WORDS = ["Beautiful", "is", "better", "than", "ugly"]


@pytest.mark.parametrize(
    ("i", "j"),
    [
        (1, 4),
        (2, 2),
        (10, 20),
    ],
)
def test_legacy_getslice_returns_wordlist_of_words(i, j):
    words = LegacyWordList(WORDS)

    result = words.__getslice__(i, j)

    assert isinstance(result, tb.WordList)
    assert result == tb.WordList(WORDS[i:j])
    assert all(isinstance(word, tb.Word) for word in result)
