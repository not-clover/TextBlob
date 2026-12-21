from textblob._text import lazylist


class RecordingLazyList(lazylist):
    def __init__(self, values):
        super().__init__()
        self._values = tuple(values)
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        for value in self._values:
            list.append(self, value)


def test_base_load_is_a_noop():
    items = lazylist(["existing"])

    assert items.load() is None
    assert list.__len__(items) == 1
    assert list.__repr__(items) == "['existing']"


def test_repr_loads_once_and_returns_list_repr():
    items = RecordingLazyList(["alpha", "beta"])

    assert repr(items) == "['alpha', 'beta']"
    assert items.load_calls == 1
    assert repr(items) == "['alpha', 'beta']"
    assert items.load_calls == 1


def test_len_loads_once_and_returns_list_length():
    items = RecordingLazyList(["alpha", "beta"])

    assert len(items) == 2
    assert items.load_calls == 1
    assert len(items) == 2
    assert items.load_calls == 1


def test_iteration_loads_once_and_yields_list_items():
    items = RecordingLazyList(["alpha", "beta"])

    iterator = iter(items)
    assert list(iterator) == ["alpha", "beta"]
    assert items.load_calls == 1
    assert list(items) == ["alpha", "beta"]
    assert items.load_calls == 1


def test_containment_loads_once_and_returns_list_membership():
    items = RecordingLazyList(["alpha", "beta"])

    assert ("beta" in items) is True
    assert items.load_calls == 1
    assert ("missing" in items) is False
    assert items.load_calls == 1
