from textblob._text import lazylist


class RecordingLazyList(lazylist):
    """A lazylist that records how many times load() has run."""

    def __init__(self, values):
        self.values = list(values)
        self.loads = 0

    def load(self):
        self.loads += 1
        for value in self.values:
            list.append(self, value)


def test_base_load_is_noop():
    items = lazylist()

    assert items.load() is None
    assert list.__len__(items) == 0
    assert items == []


def test_repr_triggers_load_once():
    items = RecordingLazyList([1, 2, 3])

    assert repr(items) == "[1, 2, 3]"
    assert items.loads == 1

    assert repr(items) == "[1, 2, 3]"
    assert items.loads == 1


def test_len_triggers_load_once():
    items = RecordingLazyList(["a", "b"])

    assert len(items) == 2
    assert items.loads == 1

    assert len(items) == 2
    assert items.loads == 1


def test_iteration_triggers_load_once():
    items = RecordingLazyList(["a", "b"])

    assert list(items) == ["a", "b"]
    assert items.loads == 1

    assert list(items) == ["a", "b"]
    assert items.loads == 1


def test_containment_triggers_load_once():
    items = RecordingLazyList(["a", "b"])

    assert "a" in items
    assert "z" not in items
    assert items.loads == 1

    assert "b" in items
    assert items.loads == 1


def test_only_first_lazy_operation_loads():
    items = RecordingLazyList([1, 2, 3])

    assert len(items) == 3
    assert repr(items) == "[1, 2, 3]"
    assert list(items) == [1, 2, 3]
    assert 2 in items
    assert 9 not in items

    assert items.loads == 1