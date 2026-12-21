"""Tests for lazydict loading behavior in textblob._text."""

import pytest

from textblob._text import lazydict


class RecordingLazyDict(lazydict):
    """A lazydict that records loads and populates through dict.__setitem__."""

    def __init__(self, source):
        super().__init__()
        self.source = dict(source)
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        for key, value in self.source.items():
            dict.__setitem__(self, key, value)


def test_base_load_is_a_noop():
    lazy = lazydict()

    assert lazy.load() is None
    assert lazy == {}


def test_repr_triggers_load_and_matches_dict_repr():
    lazy = RecordingLazyDict({"alpha": 1, "beta": 2})

    assert repr(lazy) == "{'alpha': 1, 'beta': 2}"
    assert lazy.load_calls == 1
    assert lazy.__repr__() == repr({"alpha": 1, "beta": 2})
    assert lazy.load_calls == 1


def test_iteration_triggers_load_and_matches_dict_iteration():
    lazy = RecordingLazyDict({"alpha": 1, "beta": 2})

    assert list(lazy) == ["alpha", "beta"]
    assert lazy.load_calls == 1


def test_item_assignment_triggers_load_and_matches_dict_assignment():
    lazy = RecordingLazyDict({"alpha": 1})
    expected = {"alpha": 1}

    lazy["beta"] = 2
    expected["beta"] = 2

    assert dict(lazy) == expected
    assert lazy.load_calls == 1

    explicit = RecordingLazyDict({"alpha": 1})
    assert explicit.__setitem__("beta", 2) is None
    assert dict(explicit) == expected
    assert explicit.load_calls == 1


def test_items_triggers_load_and_matches_dict_items():
    lazy = RecordingLazyDict({"alpha": 1, "beta": 2})

    assert list(lazy.items()) == [("alpha", 1), ("beta", 2)]
    assert lazy.load_calls == 1


def test_keys_triggers_load_and_matches_dict_keys():
    lazy = RecordingLazyDict({"alpha": 1, "beta": 2})

    assert list(lazy.keys()) == ["alpha", "beta"]
    assert lazy.load_calls == 1


def test_values_triggers_load_and_matches_dict_values():
    lazy = RecordingLazyDict({"alpha": 1, "beta": 2})

    assert list(lazy.values()) == [1, 2]
    assert lazy.load_calls == 1


def test_update_triggers_load_and_matches_dict_update():
    lazy = RecordingLazyDict({"alpha": 1})
    expected = {"alpha": 1}

    assert lazy.update({"alpha": 10, "beta": 2}) is None
    assert expected.update({"alpha": 10, "beta": 2}) is None

    assert dict(lazy) == expected
    assert lazy.load_calls == 1


def test_pop_triggers_load_and_matches_dict_pop():
    lazy = RecordingLazyDict({"alpha": 1, "beta": 2})
    expected = {"alpha": 1, "beta": 2}

    assert lazy.pop("beta") == expected.pop("beta") == 2
    assert dict(lazy) == expected
    assert lazy.load_calls == 1


def test_pop_with_default_triggers_load_and_matches_dict_pop():
    lazy = RecordingLazyDict({"alpha": 1})

    assert lazy.pop("missing", 42) == 42
    assert dict(lazy) == {"alpha": 1}
    assert lazy.load_calls == 1


def test_pop_missing_key_triggers_load_and_raises_key_error():
    lazy = RecordingLazyDict({"alpha": 1})

    with pytest.raises(KeyError) as excinfo:
        lazy.pop("missing")

    assert excinfo.value.args == ("missing",)
    assert dict(lazy) == {"alpha": 1}
    assert lazy.load_calls == 1


def test_popitem_triggers_load_and_matches_dict_popitem():
    lazy = RecordingLazyDict({"only": 7})

    assert lazy.popitem() == ("only", 7)
    assert dict.copy(lazy) == {}
    assert lazy.load_calls == 1