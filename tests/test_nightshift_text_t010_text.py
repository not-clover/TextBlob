from textblob._text import lazylist


class SeededLazyList(lazylist):
    def __init__(self):
        super().__init__()
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        for value in ("alpha", "beta", "gamma"):
            list.append(self, value)


def assert_rebound_to_list(instance, method_name):
    rebound = instance.__dict__[method_name]
    assert rebound.__self__ is instance
    assert rebound.__func__ is getattr(list, method_name)
    return rebound


def test_repr_loads_and_rebinds_and_stays_usable():
    items = SeededLazyList()
    assert items.load_calls == 0

    assert repr(items) == "['alpha', 'beta', 'gamma']"
    assert items.load_calls == 1

    rebound = assert_rebound_to_list(items, "__repr__")
    assert rebound() == "['alpha', 'beta', 'gamma']"
    assert repr(items) == "['alpha', 'beta', 'gamma']"
    assert items.load_calls == 1


def test_len_loads_and_rebinds_and_stays_usable():
    items = SeededLazyList()
    assert items.load_calls == 0

    assert len(items) == 3
    assert items.load_calls == 1

    rebound = assert_rebound_to_list(items, "__len__")
    assert rebound() == 3
    assert len(items) == 3
    assert items.load_calls == 1


def test_iter_loads_and_rebinds_and_stays_usable():
    items = SeededLazyList()
    assert items.load_calls == 0

    first_iterator = iter(items)
    assert list(first_iterator) == ["alpha", "beta", "gamma"]
    assert items.load_calls == 1

    rebound = assert_rebound_to_list(items, "__iter__")
    assert list(rebound()) == ["alpha", "beta", "gamma"]
    assert list(iter(items)) == ["alpha", "beta", "gamma"]
    assert items.load_calls == 1


def test_contains_loads_and_rebinds_and_stays_usable():
    items = SeededLazyList()
    assert items.load_calls == 0

    assert ("beta" in items) is True
    assert items.load_calls == 1

    rebound = assert_rebound_to_list(items, "__contains__")
    assert rebound("beta") is True
    assert rebound("delta") is False
    assert ("beta" in items) is True
    assert ("delta" in items) is False
    assert items.load_calls == 1
