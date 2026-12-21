"""Tests for the non-string assignment branch of WordList.__setitem__."""

import textblob as tb


def test_setitem_stores_an_arbitrary_object_unchanged():
    words = tb.WordList(["alpha", "beta", "gamma"])
    marker = object()

    words[1] = marker

    assert words[1] is marker
    assert type(words[1]) is object


def test_setitem_with_negative_index_stores_non_string_unchanged():
    words = tb.WordList(["alpha", "beta", "gamma"])
    marker = object()

    words[-2] = marker

    assert words[-2] is marker
    assert list(words) == ["alpha", marker, "gamma"]


def test_setitem_slice_stores_non_string_values_unchanged():
    words = tb.WordList(["alpha", "beta", "gamma", "delta"])
    marker = object()
    replacements = [marker, 42, None]

    words[1:4] = replacements

    stored = list.__getitem__(words, slice(1, 4))
    assert stored[0] is marker
    assert stored[1] == 42
    assert stored[2] is None
    assert list(words) == ["alpha", marker, 42, None]


def test_setitem_contrasts_string_conversion_with_non_string_assignment():
    words = tb.WordList(["alpha", "beta", "gamma"])
    marker = object()

    words[0] = "delta"
    words[-1] = marker

    assert isinstance(words[0], tb.Word)
    assert words[0] == "delta"
    assert words[-1] is marker
    assert not isinstance(words[-1], tb.Word)