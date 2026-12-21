import io

import pytest

from textblob import formats


def test_bare_base_format_to_iterable_raises_not_implemented():
    fmt = formats.BaseFormat(io.StringIO(""))

    with pytest.raises(NotImplementedError) as excinfo:
        fmt.to_iterable()

    assert str(excinfo.value) == 'Must implement a "to_iterable" method.'
    assert excinfo.value.__cause__ is None


def test_bare_base_format_detect_raises_not_implemented():
    fmt = formats.BaseFormat(io.StringIO(""))

    with pytest.raises(NotImplementedError) as excinfo:
        fmt.detect("some,stream")

    assert str(excinfo.value) == 'Must implement a "detect" class method.'
    assert excinfo.value.__cause__ is None
