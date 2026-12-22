from textblob._text import lazydict, lazylist


def test_lazydict_load_returns_none_and_leaves_instance_empty():
    data = lazydict()

    assert data.load() is None
    assert dict.__len__(data) == 0


def test_lazylist_load_returns_none_and_leaves_instance_empty():
    data = lazylist()

    assert data.load() is None
    assert list.__len__(data) == 0
