from types import SimpleNamespace

import pytest

from textblob.utils import is_filelike


@pytest.mark.parametrize("read_value", [None, 42, "read"])
def test_is_filelike_returns_false_when_read_is_not_callable(read_value):
    obj = SimpleNamespace(read=read_value)

    assert hasattr(obj, "read")
    assert not callable(obj.read)
    assert is_filelike(obj) is False


def test_is_filelike_ignores_other_file_methods_when_read_is_not_callable():
    obj = SimpleNamespace(read=42, seek=lambda: None)

    assert callable(obj.seek)
    assert is_filelike(obj) is False


def test_is_filelike_does_not_invoke_a_callable_read_attribute():
    class ReadRaises:
        def read(self):
            raise AssertionError("is_filelike must not call read")

    assert is_filelike(ReadRaises()) is True