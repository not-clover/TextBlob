"""Tests for :class:`textblob._text.lazydict` lazy loading behavior."""

import pytest

from textblob._text import lazydict


class RecordingLazyDict(lazydict):
    """A lazydict subclass that records loads and populates via dict.__setitem__."""

    def __init__(self, initial=None):
        super().__init__()
        self.load_count = 0
        self.initial = dict(initial or {})

    def load(self):
        self.load_count += 1
        for key, value in self.initial.items():
            dict.__setitem__(self, key, value)


def test_new_lazydict_is_empty_until_used():
    lazy = RecordingLazyDict({"a": 1})

    assert lazy.load_count == 0
    assert dict.__len__(lazy) == 0


def test_base_load_is_noop():
    lazy = lazydict()

    assert lazy.load() is None
    assert dict(lazy) == {}
    assert repr(lazy) == "{}"
    assert dict.__len__(lazy) == 0


def test_repr_loads_and_matches_dict():
    lazy = RecordingLazyDict({"alpha": 1, "beta": 2})
    plain = {"alpha": 1, "beta": 2}

    assert repr(lazy) == repr(plain)
    assert lazy.load_count == 1
    assert dict(lazy) == plain
    assert repr(lazy) == repr(plain)
    assert lazy.load_count == 1


def test_iteration_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1, "b": 2, "c": 3})
    plain = {"a": 1, "b": 2, "c": 3}

    iterator = iter(lazy)
    assert iter(iterator) is iterator
    assert list(iterator) == list(plain)
    assert lazy.load_count == 1
    assert list(lazy) == list(plain)
    assert lazy.load_count == 1


def test_item_assignment_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1})
    plain = {"a": 1}

    lazy["b"] = 2
    plain["b"] = 2
    assert dict(lazy) == plain
    assert lazy.load_count == 1

    lazy["a"] = 10
    plain["a"] = 10
    assert dict(lazy) == plain
    assert lazy.load_count == 1


def test_items_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1, "b": 2})
    plain = {"a": 1, "b": 2}

    assert lazy.items() == plain.items()
    assert lazy.load_count == 1


def test_keys_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1, "b": 2})
    plain = {"a": 1, "b": 2}

    assert lazy.keys() == plain.keys()
    assert lazy.load_count == 1


def test_values_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1, "b": 2})
    plain = {"a": 1, "b": 2}

    assert list(lazy.values()) == list(plain.values())
    assert lazy.load_count == 1


def test_update_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1})
    plain = {"a": 1}

    assert lazy.update({"b": 2}) is None
    plain.update({"b": 2})
    assert dict(lazy) == plain
    assert lazy.load_count == 1

    assert lazy.update({"a": 10, "c": 3}) is None
    plain.update({"a": 10, "c": 3})
    assert dict(lazy) == plain
    assert lazy.load_count == 1


def test_pop_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1, "b": 2})
    plain = {"a": 1, "b": 2}

    assert lazy.pop("a") == plain.pop("a") == 1
    assert lazy.load_count == 1
    assert dict(lazy) == plain
    assert lazy.pop("missing", "fallback") == "fallback"
    assert dict(lazy) == plain

    with pytest.raises(KeyError):
        lazy.pop("missing")
    with pytest.raises(KeyError):
        plain.pop("missing")


def test_popitem_loads_and_matches_dict():
    lazy = RecordingLazyDict({"a": 1, "b": 2})
    plain = {"a": 1, "b": 2}

    assert lazy.popitem() == plain.popitem()
    assert lazy.load_count == 1
    assert dict(lazy) == plain

    assert lazy.popitem() == plain.popitem()
    assert lazy.load_count == 1
    assert dict.copy(lazy) == plain == {}

    with pytest.raises(KeyError):
        lazy.popitem()
    with pytest.raises(KeyError):
        plain.popitem()
    assert dict.copy(lazy) == {}