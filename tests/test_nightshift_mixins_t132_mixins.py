"""Tests for StringlikeMixin.split (src/textblob/mixins.py line 144)."""

import pytest

from textblob.mixins import StringlikeMixin


class Stringlike(StringlikeMixin):
    """Minimal StringlikeMixin implementation backed by a plain string."""

    def __init__(self, text):
        self.text = text

    def _strkey(self):
        return self.text


def test_split_defaults_to_whitespace_splitting():
    text = "  Beautiful\tis   better\nthan  ugly "
    result = Stringlike(text).split()

    assert result == text.split()
    assert result == ["Beautiful", "is", "better", "than", "ugly"]


def test_split_with_explicit_separator():
    result = Stringlike("Beautiful,is,better").split(",")

    assert result == ["Beautiful", "is", "better"]
    assert result == "Beautiful,is,better".split(",")


def test_split_with_maxsplit():
    assert Stringlike("one two three four").split(None, 2) == [
        "one",
        "two",
        "three four",
    ]
    assert Stringlike("one,two,three").split(",", 1) == ["one", "two,three"]
    assert Stringlike("one,two,three").split(",", 0) == ["one,two,three"]


def test_split_repeated_separators_match_str_semantics():
    # Runs of whitespace collapse when sep is None.
    assert Stringlike("a  b\t\tc").split() == ["a", "b", "c"]
    # Repeated explicit separators produce empty fields.
    assert Stringlike("a,,b,").split(",") == ["a", "", "b", ""]
    assert Stringlike("a,,b,").split(",") == "a,,b,".split(",")


def test_split_empty_input():
    assert Stringlike("").split() == []
    assert Stringlike("").split(",") == [""]
    assert Stringlike("").split(None, 0) == []
    assert Stringlike("").split(",") == "".split(",")


def test_split_returns_plain_list_and_propagates_separator_error():
    assert isinstance(Stringlike("a b").split(), list)

    with pytest.raises(ValueError, match="^empty separator$"):
        Stringlike("abc").split("")