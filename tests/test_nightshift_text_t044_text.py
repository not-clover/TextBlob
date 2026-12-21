"""Tests for the named entity helpers in textblob._text."""

from textblob._text import Entities


def test_apply_advances_through_nonmatches_and_returns_original_tokens():
    entities = Entities()
    tokens = [["No", "DT"], ["entities", "NNS"], ["here", "RB"]]

    result = entities.apply(tokens)

    assert result is tokens
    assert result == [["No", "DT"], ["entities", "NNS"], ["here", "RB"]]


def test_apply_continues_past_nonmatches_to_tag_entity():
    entities = Entities()
    entities.append("Hooloovoo")
    tokens = [["Just", "RB"], ["Hooloovoo", "NN"]]

    result = entities.apply(tokens)

    assert result is tokens
    assert result == [["Just", "RB"], ["Hooloovoo", "NNP-PERS"]]


def test_append_lowercases_entities_and_defaults_to_pers():
    entities = Entities()

    assert entities.append("Hooloovoo") is None
    assert entities.append("New York", "LOC") is None
    assert dict(entities) == {
        "hooloovoo": [["hooloovoo", "pers"]],
        "new": [["new", "york", "loc"]],
    }


def test_extend_appends_each_entity_name_pair():
    entities = Entities()

    assert (
        entities.extend(
            [("Ada Lovelace", "PERS"), ("World Health Organization", "ORG")]
        )
        is None
    )
    assert dict(entities) == {
        "ada": [["ada", "lovelace", "pers"]],
        "world": [["world", "health", "organization", "org"]],
    }
