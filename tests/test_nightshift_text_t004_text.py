"""Tests for the base lazy container ``load`` hooks."""

from textblob._text import lazydict, lazylist


def test_lazydict_load_returns_none_and_leaves_empty_dict_unchanged():
    mapping = lazydict()

    assert mapping.load() is None
    assert dict.__len__(mapping) == 0


def test_lazylist_load_returns_none_and_leaves_empty_list_unchanged():
    values = lazylist()

    assert values.load() is None
    assert list.__len__(values) == 0
