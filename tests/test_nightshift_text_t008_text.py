"""Tests for lazydict lazy-loading behavior in textblob._text."""

import pytest

from textblob._text import lazydict


DATA = {"alpha": 1, "beta": 2, "gamma": 3}


class RecordingLazyDict(lazydict):
    """lazydict subclass that records loads and populates via dict.__setitem__."""

    def __init__(self, data=None):
        super().__init__()
        self.load_calls = 0
        self.source = dict(DATA if data is None else data)

    def load(self):
        self.load_calls += 1
        for key, value in self.source.items():
            dict.__setitem__(self, key, value)


def test_base_load_is_noop():
    d = lazydict()

    assert d.load() is None
    assert dict.__len__(d) == 0


def test_load_populates_through_dict_setitem():
    d = RecordingLazyDict()

    assert dict.__len__(d) == 0
    assert d.load() is None
    assert d.load_calls == 1
    assert dict(d.items()) == DATA


def test_repr_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert repr(d) == repr(expected) == "{'alpha': 1, 'beta': 2, 'gamma': 3}"
    assert d.load_calls == 1


def test_iter_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert list(d) == list(expected) == ["alpha", "beta", "gamma"]
    assert d.load_calls == 1


def test_setitem_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    d["delta"] = 4
    expected["delta"] = 4

    assert d.load_calls == 1
    assert dict(d.items()) == expected == {"alpha": 1, "beta": 2, "gamma": 3, "delta": 4}


def test_items_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert list(d.items()) == list(expected.items()) == [
        ("alpha", 1),
        ("beta", 2),
        ("gamma", 3),
    ]
    assert d.load_calls == 1


def test_keys_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert list(d.keys()) == list(expected.keys()) == ["alpha", "beta", "gamma"]
    assert d.load_calls == 1


def test_values_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert list(d.values()) == list(expected.values()) == [1, 2, 3]
    assert d.load_calls == 1


def test_update_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert d.update({"beta": 20, "delta": 4}) is None
    expected.update({"beta": 20, "delta": 4})

    assert d.load_calls == 1
    assert dict(d.items()) == expected == {"alpha": 1, "beta": 20, "gamma": 3, "delta": 4}


def test_pop_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert d.pop("beta") == expected.pop("beta") == 2

    assert d.load_calls == 1
    assert dict(d.items()) == expected == {"alpha": 1, "gamma": 3}


def test_pop_missing_key_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    with pytest.raises(KeyError) as lazy_error:
        d.pop("missing")
    with pytest.raises(KeyError) as dict_error:
        expected.pop("missing")

    assert lazy_error.value.args == dict_error.value.args == ("missing",)
    assert d.load_calls == 1
    assert d.pop("missing", "fallback") == "fallback"


def test_popitem_triggers_load_and_matches_dict():
    d = RecordingLazyDict()
    expected = dict(DATA)

    assert d.load_calls == 0
    assert d.popitem() == expected.popitem() == ("gamma", 3)

    assert d.load_calls == 1
    assert dict(d.items()) == expected == {"alpha": 1, "beta": 2}


def test_load_runs_only_once_across_operations():
    d = RecordingLazyDict()

    d.keys()
    d.values()
    d.items()
    d["delta"] = 4
    d.get("alpha")
    assert "beta" in d
    assert d["gamma"] == 3

    assert d.load_calls == 1