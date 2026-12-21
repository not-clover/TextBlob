"""Tests for the named entity recognizer in textblob._text."""

import pytest

from textblob._text import Entities


ENTITY_DATA = """\
Alexander the Great PERS
Ada Lovelace PERS
Ada Byron LOC
;;; a comment
"""


def test_entities_defaults():
    entities = Entities()

    assert entities.path == ""
    assert entities.tag == "NNP"
    assert entities.cmd == ("pers", "loc", "org")
    assert entities.lexicon == {}
    assert len(entities) == 0


def test_entities_uses_configured_lexicon_path_and_tag():
    lexicon = {"known": "NNP"}
    entities = Entities(lexicon=lexicon, path=ENTITY_DATA, tag="NNP-CUSTOM")

    assert entities.lexicon is lexicon
    assert entities.path == ENTITY_DATA
    assert entities.tag == "NNP-CUSTOM"


def test_load_lowercases_entries_and_indexes_by_first_word():
    entities = Entities(path=ENTITY_DATA)

    assert entities["alexander"] == [["alexander", "the", "great", "pers"]]
    assert entities["ada"] == [
        ["ada", "lovelace", "pers"],
        ["ada", "byron", "loc"],
    ]
    assert "Alexander" not in entities
    assert set(entities.keys()) == {"alexander", "ada"}


@pytest.mark.parametrize(
    ("word", "tag"),
    [
        ("http://www.domain.com/path", "NNP-URL"),
        # RE_ENTITY2 ends in a character class, so it matches a single
        # character after the final dot rather than a full ".com" suffix.
        ("www.example.c", "NNP-WWW"),
        ("john.doe+tag@example.co.uk", "NNP-EMAIL"),
    ],
    ids=["http-url", "www-domain", "email"],
)
def test_apply_tags_regex_matches_with_configured_tag(word, tag):
    entities = Entities(tag=tag)
    tokens = [[word, "NN"]]

    assert entities.apply(tokens) is tokens
    assert tokens == [[word, tag]]


def test_apply_known_entity_from_loaded_lexicon():
    entities = Entities(path="Alexander the Great pers\n")
    tokens = [["Alexander", "NNP"], ["the", "DT"], ["Great", "NNP"]]

    assert entities.apply(tokens) == [
        ["Alexander", "NNP-PERS"],
        ["the", "NNP-PERS"],
        ["Great", "NNP-PERS"],
    ]