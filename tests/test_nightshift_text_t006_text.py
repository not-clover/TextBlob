"""Tests for the lazydict helper in textblob._text."""

import pytest

from textblob._text import lazydict


class SeededLazyDict(lazydict):
    """A lazydict that seeds itself through dict.__setitem__ and counts loads."""

    def __init__(self, seed=None):
        super().__init__()
        self._seed = dict(seed or {})
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        for key, value in self._seed.items():
            dict.__setitem__(self, key, value)


def make_lazydict():
    return SeededLazyDict({"alpha": 1, "beta": 2})


def assert_rebound_to_dict(d, method_name):
    """The named method was rebound on the instance to the plain dict method."""
    bound = vars(d)[method_name]
    assert bound.__self__ is d
    assert bound.__func__ is getattr(dict, method_name)


def test_repr_loads_before_delegation_and_rebinds_repr():
    d = make_lazydict()
    assert dict.__len__(d) == 0
    assert d.load_calls == 0

    assert repr(d) == "{'alpha': 1, 'beta': 2}"
    assert d.load_calls == 1
    assert dict.__len__(d) == 2
    assert_rebound_to_dict(d, "__repr__")

    # The rebound method is a usable bound dict method and does not reload.
    assert vars(d)["__repr__"]() == "{'alpha': 1, 'beta': 2}"
    assert repr(d) == "{'alpha': 1, 'beta': 2}"
    assert d.load_calls == 1


def test_iteration_loads_and_rebinds_iter():
    d = make_lazydict()

    iterator = iter(d)
    assert d.load_calls == 1
    assert list(iterator) == ["alpha", "beta"]
    assert_rebound_to_dict(d, "__iter__")

    assert list(d.__iter__()) == ["alpha", "beta"]
    assert list(d) == ["alpha", "beta"]
    assert d.load_calls == 1


def test_assignment_loads_then_rebinds_setitem():
    d = make_lazydict()

    d["gamma"] = 3
    assert d.load_calls == 1
    assert dict.__getitem__(d, "gamma") == 3
    assert list(dict.keys(d)) == ["alpha", "beta", "gamma"]
    assert_rebound_to_dict(d, "__setitem__")

    # Both the explicit rebound method and normal assignment keep working.
    d.__setitem__("delta", 4)
    d["epsilon"] = 5
    assert d.load_calls == 1
    assert dict.__getitem__(d, "delta") == 4
    assert dict.__getitem__(d, "epsilon") == 5


def test_items_keys_values_load_and_rebind():
    d = make_lazydict()

    assert list(d.items()) == [("alpha", 1), ("beta", 2)]
    assert d.load_calls == 1
    assert list(d.keys()) == ["alpha", "beta"]
    assert list(d.values()) == [1, 2]
    assert d.load_calls == 1

    assert_rebound_to_dict(d, "items")

    # Only the method that actually triggered load() is rebound; the others
    # remain lazy wrappers that delegate to dict without reloading.
    assert "keys" not in vars(d)
    assert "values" not in vars(d)

    # Delegation stays a live view of the underlying dict.
    dict.__setitem__(d, "gamma", 3)
    assert list(d.items()) == [("alpha", 1), ("beta", 2), ("gamma", 3)]
    assert list(d.keys()) == ["alpha", "beta", "gamma"]
    assert list(d.values()) == [1, 2, 3]
    assert d.load_calls == 1


def test_update_loads_then_rebinds_and_accepts_mappings_and_iterables():
    d = make_lazydict()

    assert d.update({"gamma": 3}) is None
    assert d.load_calls == 1
    assert list(d.items()) == [("alpha", 1), ("beta", 2), ("gamma", 3)]
    assert_rebound_to_dict(d, "update")

    d.update([("delta", 4)])
    d.update({"alpha": 10})
    assert d.load_calls == 1
    assert list(d.items()) == [
        ("alpha", 10),
        ("beta", 2),
        ("gamma", 3),
        ("delta", 4),
    ]


def test_pop_loads_rebinds_and_does_not_reload_when_empty():
    d = make_lazydict()

    assert d.pop("beta") == 2
    assert d.load_calls == 1
    assert list(d.items()) == [("alpha", 1)]
    assert_rebound_to_dict(d, "pop")

    assert d.pop("beta", "missing") == "missing"
    assert d.pop("alpha") == 1
    assert dict.__len__(d) == 0
    assert d.load_calls == 1

    # Emptying the dict must not retrigger load through a stale lazy method.
    assert d.pop("alpha", None) is None
    with pytest.raises(KeyError) as excinfo:
        d.pop("alpha")
    assert excinfo.value.args == ("alpha",)
    assert d.load_calls == 1


def test_popitem_loads_rebinds_and_does_not_reload_when_empty():
    d = make_lazydict()

    assert d.popitem() == ("beta", 2)
    assert d.load_calls == 1
    assert list(d.items()) == [("alpha", 1)]
    assert_rebound_to_dict(d, "popitem")

    assert d.popitem() == ("alpha", 1)
    assert dict.__len__(d) == 0
    assert d.load_calls == 1

    # With no items left, the rebound dict method raises instead of reloading.
    with pytest.raises(KeyError):
        d.popitem()
    assert d.load_calls == 1
    assert dict.__len__(d) == 0