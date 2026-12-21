from textblob._text import lazylist


class LoadingList(lazylist):
    def __init__(self, values):
        super().__init__()
        self._values = values
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        for value in self._values:
            list.append(self, value)


def test_insert_loads_empty_list_and_uses_requested_index():
    items = LoadingList(["first", "third"])

    assert items.insert(1, "second") is None

    assert items == ["first", "second", "third"]
    assert items[1] == "second"
    assert items.load_calls == 1


def test_insert_with_negative_index_loads_empty_list():
    items = LoadingList(["first", "third"])

    assert items.insert(-1, "second") is None

    assert items == ["first", "second", "third"]
    assert items[1] == "second"
    assert items.load_calls == 1


def test_append_loads_empty_list_before_appending():
    items = LoadingList(["loaded"])

    assert items.append("appended") is None

    assert items == ["loaded", "appended"]
    assert items.load_calls == 1


def test_extend_loads_empty_list_before_extending():
    items = LoadingList(["first"])

    assert items.extend(["second", "third"]) is None

    assert items == ["first", "second", "third"]
    assert items.load_calls == 1


def test_remove_loads_empty_list_before_removing_first_match():
    items = LoadingList(["repeat", "keep", "repeat"])

    assert items.remove("repeat") is None

    assert items == ["keep", "repeat"]
    assert items.load_calls == 1


def test_pop_loads_empty_list_and_removes_requested_index():
    items = LoadingList(["first", "second", "third"])

    assert items.pop(1) == "second"

    assert items == ["first", "third"]
    assert items.load_calls == 1


def test_pop_defaults_to_last_item_after_loading():
    items = LoadingList(["first", "last"])

    assert items.pop() == "last"

    assert items == ["first"]
    assert items.load_calls == 1