import pytest

from textblob import formats
from textblob.classifiers import BaseClassifier


class DummyFile:
    """Minimal file-like object; contents are never parsed."""

    def read(self, *args, **kwargs):
        return ""

    def seek(self, *args, **kwargs):
        pass


def test_read_data_with_unsupported_format_raises_value_error():
    format_name = "xml"
    assert format_name not in formats.get_registry()

    classifier = BaseClassifier.__new__(BaseClassifier)
    classifier.format_kwargs = {}

    with pytest.raises(ValueError) as exc_info:
        classifier._read_data(DummyFile(), format=format_name)

    assert str(exc_info.value) == "'xml' format not supported."
