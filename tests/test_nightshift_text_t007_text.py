"""Tests for the lazydict implementation in textblob._text."""

import pytest

from textblob._text import lazydict


class SeededLazyDict(lazydict):
    """A lazydict that loads a deterministic mapping on first use."""

    def __init__(self):
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        for key, value in (("alpha", 1), ("beta", 2)):
            dict.__setitem__(self, key, value)


def test_repr_loads_before_delegation():
    d = SeededLazyDict()

    assert dict.__len__(d) == 0
    assert d.load_calls == 0
    assert repr(d) == "{'alpha': 1, 'beta': 2}"
    assert d.load_calls == 1
    assert repr(d) == "{'alpha': 1, 'beta': 2}"
    assert d.load_calls == 1


def test_iteration_loads_before_delegation():
    d = SeededLazyDict()

    assert list(d) == ["alpha", "beta"]
    assert d.load_calls == 1
    assert list(d) == ["alpha", "beta"]
    assert d.load_calls == 1


def test_assignment_loads_before_delegation():
    d = SeededLazyDict()

    d["gamma"] = 3

    assert d.load_calls == 1
    assert dict(d.items()) == {"alpha": 1, "beta": 2, "gamma": 3}

    d["alpha"] = 10

    assert dict(d.items()) == {"alpha": 10, "beta": 2, "gamma": 3}
    assert d.load_calls == 1


def test_mapping_views_load_before_delegation():
    d = SeededLazyDict()

    assert list(d.items()) == [("alpha", 1), ("beta", 2)]
    assert d.load_calls == 1
    assert list(d.keys()) == ["alpha", "beta"]
    assert list(d.values()) == [1, 2]
    assert list(d.items()) == [("alpha", 1), ("beta", 2)]
    assert d.load_calls == 1


def test_update_loads_before_delegation_and_rebinds_safely():
    d = SeededLazyDict()

    assert d.update({"beta": 20, "gamma": 30}) is None
    assert d.load_calls == 1
    assert dict(d.items()) == {"alpha": 1, "beta": 20, "gamma": 30}

    assert d.update({"gamma": 31}, delta=40) is None
    assert dict(d.items()) == {
        "alpha": 1,
        "beta": 20,
        "gamma": 31,
        "delta": 40,
    }
    assert d.load_calls == 1


def test_pop_loads_before_delegation_and_rebinds_safely():
    d = SeededLazyDict()

    assert d.pop("alpha") == 1
    assert d.load_calls == 1
    assert dict(d.items()) == {"beta": 2}

    with pytest.raises(KeyError) as excinfo:
        d.pop("alpha")
    assert excinfo.value.args == ("alpha",)

    assert d.pop("beta") == 2
    assert dict.__len__(d) == 0
    assert d.load_calls == 1

    with pytest.raises(KeyError) as excinfo:
        d.pop("beta")
    assert excinfo.value.args == ("beta",)
    assert d.load_calls == 1
    assert list(dict.items(d)) == []


def test_popitem_loads_before_delegation_and_rebinds_safely():
    d = SeededLazyDict()

    assert d.popitem() == ("beta", 2)
    assert d.load_calls == 1
    assert dict(d.items()) == {"alpha": 1}

    assert d.popitem() == ("alpha", 1)
    assert dict.__len__(d) == 0
    assert d.load_calls == 1

    with pytest.raises(KeyError) as excinfo:
        d.popitem()
    assert excinfo.value.args == ("popitem(): dictionary is empty",)
    assert d.load_calls == 1
    assert list(dict.items(d)) == []