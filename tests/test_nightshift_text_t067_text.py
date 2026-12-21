"""Tests for the suffix-based morphological tagging rules in textblob._text."""

import pytest

from textblob._text import _suffix_rules


@pytest.mark.parametrize(
    ("token", "expected_tag"),
    [
        ("running", "VBG"),
        ("quickly", "RB"),
    ],
)
def test_ing_and_ly_suffixes(token, expected_tag):
    assert _suffix_rules(token) == [token, expected_tag]


@pytest.mark.parametrize(
    ("token", "expected_tag"),
    [
        ("cats", "NNS"),
        ("this", "NN"),
        ("famous", "JJ"),
        ("class", "NN"),
    ],
)
def test_plural_s_and_exclusions(token, expected_tag):
    assert _suffix_rules(token) == [token, expected_tag]


@pytest.mark.parametrize(
    ("token", "expected_tag"),
    [
        ("readable", "JJ"),
        ("national", "JJ"),
        ("hopeful", "JJ"),
        ("visible", "JJ"),
        ("patient", "JJ"),
        ("selfish", "JJ"),
        ("active", "JJ"),
        ("hopeless", "JJ"),
        ("artistic", "JJ"),
        ("famous", "JJ"),
        ("well-known", "JJ"),
    ],
)
def test_adjective_suffixes_and_hyphens(token, expected_tag):
    assert _suffix_rules(token) == [token, expected_tag]


@pytest.mark.parametrize(
    "token",
    [
        "walked",
        "jumped",
        "complicated",
    ],
)
def test_ed_suffix(token):
    assert _suffix_rules(token) == [token, "VBN"]


@pytest.mark.parametrize(
    ("token", "expected_tag"),
    [
        ("create", "VBP"),
        ("classify", "VBP"),
        ("realise", "VBP"),
        ("realize", "VBP"),
    ],
)
def test_verb_suffixes(token, expected_tag):
    assert _suffix_rules(token) == [token, expected_tag]


@pytest.mark.parametrize(
    ("token", "initial_tag", "expected_tag"),
    [
        ("running", "NNP", "VBG"),
        ("cats", "NNP", "NNS"),
        ("famous", "NNP", "JJ"),
        ("re-create", "NN", "VBP"),
        ("re-classify", "NN", "VBP"),
        ("re-realise", "NN", "VBP"),
        ("re-realize", "NN", "VBP"),
        ("re-walked", "NN", "VBN"),
    ],
)
def test_tuple_input_and_final_tag_precedence(token, initial_tag, expected_tag):
    assert _suffix_rules((token, initial_tag)) == [token, expected_tag]


def test_list_input_is_also_unpacked():
    assert _suffix_rules(["cats", "NNP"]) == ["cats", "NNS"]