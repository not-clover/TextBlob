"""Tests for uncovered Spelling properties in textblob._text."""

import pytest

from textblob._text import Spelling


def test_spelling_path_defaults_to_empty_string():
    spelling = Spelling()

    assert spelling.path == ""


def test_spelling_path_returns_configured_path():
    spelling = Spelling("custom_spelling.txt")

    assert spelling.path == "custom_spelling.txt"


def test_spelling_language_requires_language_to_be_supplied():
    spelling = Spelling()

    with pytest.raises(AttributeError) as exc_info:
        spelling.language

    assert str(exc_info.value) == "'Spelling' object has no attribute '_language'"

    spelling._language = "en_US"

    assert spelling.language == "en_US"