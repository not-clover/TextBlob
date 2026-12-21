import pytest

from textblob.mixins import ComparableMixin, StringlikeMixin


class MinimalComparable(ComparableMixin):
    pass


class MinimalStringlike(StringlikeMixin):
    pass


def test_cmpkey_raises_not_implemented_with_guidance():
    with pytest.raises(NotImplementedError) as excinfo:
        MinimalComparable()._cmpkey()

    assert type(excinfo.value) is NotImplementedError
    assert str(excinfo.value) == "Class must implement _cmpkey method"


def test_strkey_raises_not_implemented_with_guidance():
    with pytest.raises(NotImplementedError) as excinfo:
        MinimalStringlike()._strkey()

    assert type(excinfo.value) is NotImplementedError
    assert str(excinfo.value) == "Class must implement _strkey method"