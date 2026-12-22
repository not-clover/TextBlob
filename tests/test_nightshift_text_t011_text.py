"""Tests for the lazy mutation methods on lazylist in textblob._text."""

import pytest

from textblob._text import lazylist


class RecordingLazyList(lazylist):
    """A lazylist that records load() calls and loads a fixed sequence."""

    def __init__(self, initial=()):
        self.initial = list(initial)
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        for value in self.initial:
            list.append(self, value)


def test_insert_loads_once_and_forwards_index_and_value():
    items = RecordingLazyList(["a", "c"])

    assert items.load_calls == 0
    assert items.insert(1, "b") is None

    assert items == ["a", "b", "c"]
    assert items.load_calls == 1

    # The first call replaced insert with list.insert on the instance.
    assert items.insert(0, "first") is None
    assert items.insert(-1, "last") is None
    assert items == ["first", "a", "b", "last", "c"]
    assert items.load_calls == 1


def test_append_loads_once_and_forwards_value():
    items = RecordingLazyList(["a"])

    assert items.load_calls == 0
    assert items.append("b") is None

    assert items == ["a", "b"]
    assert items.load_calls == 1

    assert items.append(None) is None
    assert items == ["a", "b", None]
    assert items.load_calls == 1


def test_extend_loads_once_and_forwards_iterable():
    items = RecordingLazyList(["a"])

    assert items.load_calls == 0
    assert items.extend(["b", "c"]) is None

    assert items == ["a", "b", "c"]
    assert items.load_calls == 1

    assert items.extend(str(n) for n in range(2)) is None
    assert items == ["a", "b", "c", "0", "1"]
    assert items.load_calls == 1


def test_remove_loads_once_and_removes_first_match():
    items = RecordingLazyList(["a", "b", "a"])

    assert items.load_calls == 0
    assert items.remove("a") is None

    assert items == ["b", "a"]
    assert items.load_calls == 1

    assert items.remove("b") is None
    assert items == ["a"]
    assert items.load_calls == 1


def test_remove_missing_value_raises_value_error_after_loading():
    items = RecordingLazyList(["a"])

    with pytest.raises(ValueError, match=r"^list\.remove\(x\): x not in list$"):
        items.remove("missing")

    assert items == ["a"]
    assert items.load_calls == 1


def test_pop_loads_once_and_defaults_to_last_item():
    items = RecordingLazyList(["a", "b"])

    assert items.load_calls == 0
    assert items.pop() == "b"

    assert items == ["a"]
    assert items.load_calls == 1

    assert items.pop() == "a"
    assert items == []
    assert items.load_calls == 1


def test_pop_forwards_index():
    items = RecordingLazyList(["a", "b", "c"])

    assert items.pop(1) == "b"
    assert items == ["a", "c"]
    assert items.load_calls == 1


def test_pop_out_of_range_raises_index_error_after_loading():
    items = RecordingLazyList(["a"])

    with pytest.raises(IndexError, match=r"^pop index out of range$"):
        items.pop(5)

    assert items == ["a"]
    assert items.load_calls == 1


def test_insert_still_forwards_arguments_when_load_adds_nothing():
    items = RecordingLazyList()

    assert items.insert(0, "x") is None

    assert items == ["x"]
    assert items.load_calls == 1