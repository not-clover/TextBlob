"""Tests for ``Spelling.train`` in ``textblob._text`` (lines 1640-1647)."""

from textblob._text import Spelling


def test_train_extracts_ascii_words_case_insensitively(tmp_path):
    model_path = tmp_path / "spelling.txt"

    Spelling.train(
        "Alpha BETA gamma delta123EPSILON foo_bar", path=str(model_path)
    )

    assert model_path.read_text(encoding="utf-8") == (
        "alpha 1\n"
        "bar 1\n"
        "beta 1\n"
        "delta 1\n"
        "epsilon 1\n"
        "foo 1\n"
        "gamma 1"
    )


def test_train_counts_repeated_words(tmp_path):
    model_path = tmp_path / "spelling.txt"

    Spelling.train("apple Banana apple BANANA apple banana", path=str(model_path))

    assert model_path.read_text(encoding="utf-8") == "apple 3\nbanana 3"


def test_train_writes_words_in_alphabetical_order(tmp_path):
    model_path = tmp_path / "spelling.txt"

    Spelling.train("zebra apple Mango banana", path=str(model_path))

    assert model_path.read_text(encoding="utf-8") == (
        "apple 1\nbanana 1\nmango 1\nzebra 1"
    )


def test_train_with_empty_input_writes_an_empty_file(tmp_path):
    model_path = tmp_path / "spelling.txt"

    Spelling.train("", path=str(model_path))

    assert model_path.exists()
    assert model_path.read_text(encoding="utf-8") == ""


def test_trained_model_can_be_loaded_by_spelling(tmp_path):
    model_path = tmp_path / "spelling.txt"
    Spelling.train("Hello hello world", path=str(model_path))

    spelling = Spelling(path=str(model_path))

    assert spelling.path == str(model_path)
    assert len(spelling) == 2
    assert spelling["hello"] == 2
    assert spelling["world"] == 1