"""Tests for lazy loading in :class:`textblob._text.lazydict`."""

import pytest

from textblob._text import lazydict


LOADED_DATA = {"a": 1, "b": 2, "c": 3}


class RecordingLazyDict(lazydict):
    """A lazydict that records loads and populates without recursion."""

    def __init__(self, data=None):
        self.load_calls = 0
        self._data = dict(LOADED_DATA if data is None else data)

    def load(self):
        self.load_calls += 1
        for key, value in self._data.items():
            dict.__setitem__(self, key, value)


def test_base_load_is_a_noop():
    lazy = lazydict()

    assert lazy.load() is None
    assert dict(lazy) == {}


def test_repr_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert repr(lazy) == repr(reference) == "{'a': 1, 'b': 2, 'c': 3}"
    assert dict(lazy) == reference
    assert lazy.load_calls == 1


def test_iteration_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert list(lazy) == list(reference) == ["a", "b", "c"]
    assert dict(lazy) == reference
    assert lazy.load_calls == 1


def test_item_assignment_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert lazy.__setitem__("d", 4) is None
    reference["d"] = 4
    lazy["b"] = 20
    reference["b"] = 20

    assert dict(lazy) == reference == {"a": 1, "b": 20, "c": 3, "d": 4}
    assert lazy.load_calls == 1


def test_items_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert list(lazy.items()) == list(reference.items()) == [
        ("a", 1),
        ("b", 2),
        ("c", 3),
    ]
    assert dict(lazy) == reference
    assert lazy.load_calls == 1


def test_keys_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert list(lazy.keys()) == list(reference.keys()) == ["a", "b", "c"]
    assert dict(lazy) == reference
    assert lazy.load_calls == 1


def test_values_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert list(lazy.values()) == list(reference.values()) == [1, 2, 3]
    assert dict(lazy) == reference
    assert lazy.load_calls == 1


def test_update_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)
    updates = {"b": 20, "d": 4}

    assert lazy.update(updates) is None
    reference.update(updates)

    assert dict(lazy) == reference == {"a": 1, "b": 20, "c": 3, "d": 4}
    assert lazy.load_calls == 1


def test_pop_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert lazy.pop("b") == reference.pop("b") == 2
    assert dict(lazy) == reference == {"a": 1, "c": 3}
    assert lazy.load_calls == 1


def test_pop_missing_key_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    with pytest.raises(KeyError) as lazy_error:
        lazy.pop("missing")
    with pytest.raises(KeyError) as reference_error:
        reference.pop("missing")

    assert lazy_error.value.args == reference_error.value.args == ("missing",)
    assert dict(lazy) == reference
    assert lazy.load_calls == 1


def test_popitem_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    reference = dict(LOADED_DATA)

    assert lazy.popitem() == reference.popitem() == ("c", 3)
    assert dict(lazy) == reference == {"a": 1, "b": 2}
    assert lazy.load_calls == 1