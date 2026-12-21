"""Tests for the mixin base-class hooks in :mod:`textblob.mixins`."""

import pytest

from textblob.mixins import ComparableMixin, StringlikeMixin


class MinimalComparable(ComparableMixin):
    pass


class MinimalStringlike(StringlikeMixin):
    pass


def test_comparable_mixin_cmpkey_requires_implementation():
    with pytest.raises(NotImplementedError) as exc_info:
        MinimalComparable()._cmpkey()

    assert str(exc_info.value) == "Class must implement _cmpkey method"


def test_stringlike_mixin_strkey_requires_implementation():
    with pytest.raises(NotImplementedError) as exc_info:
        MinimalStringlike()._strkey()

    assert str(exc_info.value) == "Class must implement _strkey method"
