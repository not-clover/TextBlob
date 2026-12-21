"""Tests for the named entity recognizer in textblob._text (Entities)."""

import pytest

from textblob._text import Entities


def test_entities_defaults():
    entities = Entities()

    assert entities.path == ""
    assert entities.tag == "NNP"
    assert entities.cmd == ("pers", "loc", "org")
    assert entities.lexicon == {}
    assert dict(entities) == {}


def test_entities_custom_path_and_tag():
    entities = Entities(path="New York LOC", tag="NNPS")

    assert entities.path == "New York LOC"
    assert entities.tag == "NNPS"


def test_entities_uses_supplied_lexicon():
    lexicon = {"existing": "NN"}

    entities = Entities(lexicon=lexicon)

    assert entities.lexicon is lexicon
    assert len(entities) == 0


def test_load_indexes_entities_by_lowercase_first_word():
    entities = Entities(path="Alexander the Great PERS\nNew York LOC\nNew Jersey LOC\n")

    assert entities["alexander"] == [["alexander", "the", "great", "pers"]]
    assert entities["new"] == [
        ["new", "york", "loc"],
        ["new", "jersey", "loc"],
    ]
    with pytest.raises(KeyError):
        entities["Alexander"]


def test_apply_tags_http_urls_with_configured_tag():
    entities = Entities(tag="NNP-URL")
    tokens = [["http://example.com/path", "NN"], ["hello", "NN"]]

    result = entities.apply(tokens)

    assert result is tokens
    assert result == [
        ["http://example.com/path", "NNP-URL"],
        ["hello", "NN"],
    ]


def test_apply_tags_www_domains_with_configured_tag():
    entities = Entities(tag="NNP-WWW")
    # RE_ENTITY2's trailing character class matches one character, so this is
    # the form of www domain the pattern recognizes.
    tokens = [["www.example.c", "NN"], ["hello", "NN"]]

    result = entities.apply(tokens)

    assert result == [
        ["www.example.c", "NNP-WWW"],
        ["hello", "NN"],
    ]


def test_apply_tags_email_addresses_with_configured_tag():
    entities = Entities(tag="NNP-EMAIL")
    tokens = [["Contact", "NN"], ["name@example.com", "NN"]]

    result = entities.apply(tokens)

    assert result == [
        ["Contact", "NN"],
        ["name@example.com", "NNP-EMAIL"],
    ]


def test_apply_tags_known_entities_with_lexicon_suffix():
    entities = Entities(path="New York LOC\nGoogle ORG\n")
    tokens = [
        ["New", "NNP"],
        ["York", "NNP"],
        ["is", "VB"],
        ["Google", "NNP"],
    ]

    result = entities.apply(tokens)

    assert result == [
        ["New", "NNP-LOC"],
        ["York", "NNP-LOC"],
        ["is", "VB"],
        ["Google", "NNP-ORG"],
    ]