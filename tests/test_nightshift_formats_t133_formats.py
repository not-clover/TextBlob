import pytest

from textblob import formats


class TestBaseFormat:
    def test_to_iterable_raises_not_implemented_error(self):
        base_format = formats.BaseFormat(None)

        with pytest.raises(NotImplementedError) as exc_info:
            base_format.to_iterable()

        assert str(exc_info.value) == 'Must implement a "to_iterable" method.'

    def test_detect_raises_not_implemented_error(self):
        base_format = formats.BaseFormat(None)

        with pytest.raises(NotImplementedError) as exc_info:
            base_format.detect("stream")

        assert str(exc_info.value) == 'Must implement a "detect" class method.'
