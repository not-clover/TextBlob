"""Tests for named-entity matching in textblob._text.Entities."""

from textblob._text import Entities


def test_typed_suffix_tags_matching_token():
    entities = Entities()
    entities.append("Alice", "PERS")
    tokens = [["Alice", "NN"], ["smiled", "VBD"]]

    result = entities.apply(tokens)

    assert result is tokens
    assert result == [["Alice", "NNP-PERS"], ["smiled", "VBD"]]


def test_untyped_entity_matches_without_adding_a_suffix():
    # An entry without a recognized command suffix is an untyped entity.
    entities = Entities(path="Acme Corporation")
    tokens = [["Acme", "NN"], ["Corporation", "NNPS"], ["today", "NN"]]

    result = entities.apply(tokens)

    assert result == [
        ["Acme", "NNP"],
        ["Corporation", "NNPS"],
        ["today", "NN"],
    ]


def test_complete_multiword_match_tags_every_matched_token():
    entities = Entities()
    entities.append("Alexander the Great", "PERS")
    tokens = [
        ["Alexander", "NNP"],
        ["the", "DT"],
        ["Great", "NNPS"],
        ["wept", "VBD"],
    ]

    result = entities.apply(tokens)

    assert result == [
        ["Alexander", "NNP-PERS"],
        ["the", "NNP-PERS"],
        ["Great", "NNPS-PERS"],
        ["wept", "VBD"],
    ]


def test_mismatch_after_matching_prefix_leaves_tokens_unchanged():
    entities = Entities()
    entities.append("New York", "LOC")
    tokens = [["New", "NN"], ["Jersey", "NN"]]

    result = entities.apply(tokens)

    assert result == [["New", "NN"], ["Jersey", "NN"]]


def test_lookahead_beyond_token_list_leaves_tokens_unchanged():
    entities = Entities()
    entities.append("Alexander the Great", "PERS")
    tokens = [["Alexander", "NN"], ["the", "DT"]]

    result = entities.apply(tokens)

    assert result == [["Alexander", "NN"], ["the", "DT"]]


def test_match_advances_index_past_all_matched_tokens():
    entities = Entities()
    entities.append("New York", "LOC")
    entities.append("York", "PERS")
    tokens = [["New", "NN"], ["York", "NN"], ["York", "NN"]]

    result = entities.apply(tokens)

    assert result == [
        ["New", "NNP-LOC"],
        ["York", "NNP-LOC"],
        ["York", "NNP-PERS"],
    ]


def test_first_matching_entity_entry_wins():
    entities = Entities()
    entities.append("New York", "LOC")
    entities.append("New York", "ORG")
    tokens = [["New", "NN"], ["York", "NN"]]

    result = entities.apply(tokens)

    assert result == [["New", "NNP-LOC"], ["York", "NNP-LOC"]]
