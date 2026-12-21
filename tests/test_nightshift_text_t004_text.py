from textblob._text import lazydict


class RecordingLazyDict(lazydict):
    """A lazydict that records loads and fills itself without recursion."""

    def __init__(self, values=None):
        self.load_calls = 0
        self.source = dict(values if values is not None else {"alpha": 1, "beta": 2})

    def load(self):
        self.load_calls += 1
        for key, value in self.source.items():
            dict.__setitem__(self, key, value)


def normal_dict():
    return {"alpha": 1, "beta": 2}


def test_repr_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    assert repr(lazy) == repr(expected)
    assert lazy.load_calls == 1


def test_iteration_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    assert list(lazy) == list(expected)
    assert lazy.load_calls == 1


def test_item_assignment_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    lazy["alpha"] = 10
    lazy["gamma"] = 3
    expected["alpha"] = 10
    expected["gamma"] = 3

    assert lazy.load_calls == 1
    assert dict(lazy) == expected


def test_items_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    assert list(lazy.items()) == list(expected.items())
    assert lazy.load_calls == 1


def test_keys_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    assert list(lazy.keys()) == list(expected.keys())
    assert lazy.load_calls == 1


def test_values_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    assert list(lazy.values()) == list(expected.values())
    assert lazy.load_calls == 1


def test_update_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()
    changes = {"alpha": 10, "gamma": 3}

    assert lazy.load_calls == 0
    assert lazy.update(changes) is None
    expected.update(changes)

    assert lazy.load_calls == 1
    assert dict(lazy) == expected


def test_pop_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    assert lazy.pop("alpha") == expected.pop("alpha")
    assert lazy.load_calls == 1
    assert dict(lazy) == expected


def test_popitem_loads_and_matches_dict():
    lazy = RecordingLazyDict()
    expected = normal_dict()

    assert lazy.load_calls == 0
    assert lazy.popitem() == expected.popitem()
    assert lazy.load_calls == 1
    assert dict(lazy) == expected


def test_base_load_is_noop():
    lazy = lazydict()

    assert lazy.load() is None
    assert repr(lazy) == "{}"
    assert dict(lazy) == {}