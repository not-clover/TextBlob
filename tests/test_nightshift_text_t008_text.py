"""Tests for ``lazydict`` in :mod:`textblob._text`."""

import unittest

from textblob._text import lazydict


class SeededLazyDict(lazydict):
    """A lazydict that seeds itself from a mapping the first time it is used."""

    def __init__(self, seed=()):
        self.seed = dict(seed)
        self.load_calls = 0

    def load(self):
        self.load_calls += 1
        # Seed through dict directly so loading does not recurse into
        # lazydict.__setitem__.
        for key, value in self.seed.items():
            dict.__setitem__(self, key, value)


def raw_items(d):
    """Return the dict contents without invoking any lazydict overrides."""
    return list(dict.items(d))


class LazyDictTest(unittest.TestCase):
    def make(self, seed=(("a", 1), ("b", 2))):
        return SeededLazyDict(seed)

    def test_repr_loads_before_delegating(self):
        d = self.make()
        self.assertEqual(d.load_calls, 0)
        self.assertEqual(dict.__len__(d), 0)

        self.assertEqual(repr(d), "{'a': 1, 'b': 2}")
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(dict.__len__(d), 2)

        # The delegated method is rebound on the instance, while the special
        # method lookup on the type keeps working.
        rebound = d.__dict__["__repr__"]
        self.assertIs(rebound.__func__, dict.__repr__)
        self.assertIs(rebound.__self__, d)
        self.assertEqual(repr(d), "{'a': 1, 'b': 2}")
        self.assertEqual(d.load_calls, 1)

    def test_iteration_loads_before_delegating(self):
        d = self.make()
        self.assertEqual(list(d), ["a", "b"])
        self.assertEqual(d.load_calls, 1)

        rebound = d.__dict__["__iter__"]
        self.assertIs(rebound.__func__, dict.__iter__)
        self.assertIs(rebound.__self__, d)

        self.assertEqual(list(d), ["a", "b"])
        self.assertEqual(d.load_calls, 1)

    def test_assignment_loads_before_delegating(self):
        d = self.make()
        d["c"] = 3

        # The seed is present, so load() ran before dict.__setitem__.
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(raw_items(d), [("a", 1), ("b", 2), ("c", 3)])

        rebound = d.__dict__["__setitem__"]
        self.assertIs(rebound.__func__, dict.__setitem__)
        self.assertIs(rebound.__self__, d)

        # Rebinding does not break later assignments or trigger a reload.
        d["c"] = 30
        d["d"] = 4
        self.assertEqual(raw_items(d), [("a", 1), ("b", 2), ("c", 30), ("d", 4)])
        self.assertEqual(d.load_calls, 1)

    def test_items_keys_values_load_then_rebind(self):
        d = self.make()
        self.assertEqual(list(d.items()), [("a", 1), ("b", 2)])
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(list(d.keys()), ["a", "b"])
        self.assertEqual(list(d.values()), [1, 2])
        self.assertEqual(d.load_calls, 1)

        # Only the method that triggered the load is rebound; the others keep
        # delegating through lazydict and remain correct.
        self.assertIn("items", d.__dict__)
        self.assertNotIn("keys", d.__dict__)
        self.assertNotIn("values", d.__dict__)
        rebound = d.__dict__["items"]
        self.assertIs(rebound.__func__, dict.items)
        self.assertIs(rebound.__self__, d)

        # Rebound and delegated views keep reflecting the current contents.
        d["c"] = 3
        self.assertEqual(list(d.items()), [("a", 1), ("b", 2), ("c", 3)])
        self.assertEqual(list(d.keys()), ["a", "b", "c"])
        self.assertEqual(list(d.values()), [1, 2, 3])
        self.assertEqual(d.load_calls, 1)

    def test_update_loads_then_rebinds(self):
        d = self.make()
        d.update({"c": 3})
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(raw_items(d), [("a", 1), ("b", 2), ("c", 3)])

        rebound = d.__dict__["update"]
        self.assertIs(rebound.__func__, dict.update)
        self.assertIs(rebound.__self__, d)

        # Subsequent calls go straight to dict.update without reloading.
        d.update({"d": 4})
        self.assertEqual(raw_items(d), [("a", 1), ("b", 2), ("c", 3), ("d", 4)])
        self.assertEqual(d.load_calls, 1)

    def test_pop_loads_then_rebinds(self):
        d = self.make()
        self.assertEqual(d.pop("a"), 1)
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(raw_items(d), [("b", 2)])

        rebound = d.__dict__["pop"]
        self.assertIs(rebound.__func__, dict.pop)
        self.assertIs(rebound.__self__, d)

        with self.assertRaises(KeyError) as caught:
            d.pop("missing")
        self.assertEqual(caught.exception.args, ("missing",))
        self.assertEqual(d.load_calls, 1)

    def test_popitem_loads_then_rebinds(self):
        d = self.make()
        self.assertEqual(d.popitem(), ("b", 2))
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(raw_items(d), [("a", 1)])

        rebound = d.__dict__["popitem"]
        self.assertIs(rebound.__func__, dict.popitem)
        self.assertIs(rebound.__self__, d)

        self.assertEqual(d.popitem(), ("a", 1))
        self.assertEqual(dict.__len__(d), 0)
        self.assertEqual(raw_items(d), [])
        self.assertEqual(d.load_calls, 1)

        # The rebound method goes straight to dict.popitem, which raises on an
        # empty dict instead of reloading.
        with self.assertRaises(KeyError):
            d.popitem()
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(raw_items(d), [])

    def test_unrebound_method_reloads_after_dict_is_emptied(self):
        d = self.make()
        self.assertEqual(d.pop("a"), 1)
        self.assertEqual(d.pop("b"), 2)
        self.assertEqual(d.load_calls, 1)
        self.assertEqual(dict.__len__(d), 0)

        # keys() was never rebound, so it delegates through _lazy, which
        # loads again because the underlying dict is empty.
        self.assertEqual(list(d.keys()), ["a", "b"])
        self.assertEqual(d.load_calls, 2)
        self.assertEqual(raw_items(d), [("a", 1), ("b", 2)])


if __name__ == "__main__":
    unittest.main()