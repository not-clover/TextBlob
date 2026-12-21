"""Tests for Spelling.path and Spelling.language in textblob._text."""

import pytest

from textblob._text import Spelling


def test_spelling_path_defaults_to_empty_string():
    spelling = Spelling()

    assert spelling.path == ""


def test_spelling_path_returns_constructor_value():
    path = "models/en-spelling.txt"
    spelling = Spelling(path=path)

    assert spelling.path == path


def test_spelling_path_reflects_updated_value():
    spelling = Spelling(path="original.txt")
    assert spelling.path == "original.txt"

    spelling._path = "updated.txt"

    assert spelling.path == "updated.txt"


def test_spelling_language_raises_attribute_error_for_fresh_instance():
    spelling = Spelling()

    with pytest.raises(AttributeError) as excinfo:
        spelling.language

    assert "_language" in str(excinfo.value)


def test_spelling_language_raises_attribute_error_even_with_path_set():
    spelling = Spelling(path="models/en-spelling.txt")

    with pytest.raises(AttributeError) as excinfo:
        spelling.language

    assert "_language" in str(excinfo.value)


def test_spelling_language_returns_manually_supplied_value():
    spelling = Spelling()
    spelling._language = "en"

    assert spelling.language == "en"


def test_spelling_language_reflects_reassigned_value():
    spelling = Spelling()
    spelling._language = "fr"
    assert spelling.language == "fr"

    spelling._language = "de"

    assert spelling.language == "de"
