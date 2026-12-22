import pytest

from textblob._text import lazydict as lazy_dict_base


class SeededLazyDict(lazy_dict_base):
    def __init__(self):
        super().__init__()
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        dict.__setitem__(self, "alpha", 1)
        dict.__setitem__(self, "beta", 2)


def test_repr_loads_before_delegating():
    data = SeededLazyDict()

    assert data.load_calls == 0
    assert repr(data) == "{'alpha': 1, 'beta': 2}"
    assert data.load_calls == 1
    assert repr(data) == "{'alpha': 1, 'beta': 2}"
    assert data.load_calls == 1


def test_iteration_loads_before_delegating():
    data = SeededLazyDict()

    iterator = iter(data)

    assert data.load_calls == 1
    assert list(iterator) == ["alpha", "beta"]
    assert list(data) == ["alpha", "beta"]
    assert data.load_calls == 1


def test_assignment_loads_before_delegating():
    data = SeededLazyDict()

    data["alpha"] = 99

    assert data.load_calls == 1
    assert data["alpha"] == 99
    assert data["beta"] == 2


def test_items_loads_before_delegating_and_rebinds_safely():
    data = SeededLazyDict()

    items = data.items()

    assert data.load_calls == 1
    assert list(items) == [("alpha", 1), ("beta", 2)]

    data["gamma"] = 3

    assert list(items) == [("alpha", 1), ("beta", 2), ("gamma", 3)]
    assert list(data.items()) == [("alpha", 1), ("beta", 2), ("gamma", 3)]
    assert data.load_calls == 1


def test_keys_loads_before_delegating_and_rebinds_safely():
    data = SeededLazyDict()

    keys = data.keys()

    assert data.load_calls == 1
    assert list(keys) == ["alpha", "beta"]

    data["gamma"] = 3

    assert list(keys) == ["alpha", "beta", "gamma"]
    assert list(data.keys()) == ["alpha", "beta", "gamma"]
    assert data.load_calls == 1


def test_values_loads_before_delegating_and_rebinds_safely():
    data = SeededLazyDict()

    values = data.values()

    assert data.load_calls == 1
    assert list(values) == [1, 2]

    data["alpha"] = 10

    assert list(values) == [10, 2]
    assert list(data.values()) == [10, 2]
    assert data.load_calls == 1


def test_update_loads_before_delegating():
    data = SeededLazyDict()

    result = data.update({"alpha": 10, "gamma": 3})

    assert result is None
    assert data.load_calls == 1
    assert list(data.items()) == [("alpha", 10), ("beta", 2), ("gamma", 3)]


def test_pop_loads_before_delegating_and_rebinds_safely():
    data = SeededLazyDict()

    assert data.pop("alpha") == 1
    assert data.load_calls == 1
    assert data.pop("beta") == 2

    with pytest.raises(KeyError) as exc_info:
        data.pop("beta")

    assert exc_info.value.args == ("beta",)
    assert data.load_calls == 1


def test_popitem_loads_before_delegating_and_rebinds_safely():
    data = SeededLazyDict()

    assert data.popitem() == ("beta", 2)
    assert data.load_calls == 1
    assert data.popitem() == ("alpha", 1)

    with pytest.raises(KeyError) as exc_info:
        data.popitem()

    assert exc_info.value.args == ("popitem(): dictionary is empty",)
    assert data.load_calls == 1
