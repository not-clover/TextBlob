"""Tests for the suffix-based tagging rules in textblob._text._suffix_rules."""

import pytest

from textblob._text import _suffix_rules


@pytest.mark.parametrize("token", ["running", "jumping", "sing"])
def test_ing_suffix_sets_vbg(token):
    assert _suffix_rules(token) == [token, "VBG"]


@pytest.mark.parametrize("token", ["quickly", "fly"])
def test_ly_suffix_sets_rb(token):
    assert _suffix_rules(token) == [token, "RB"]


@pytest.mark.parametrize("token", ["cats", "dogs", "bus"])
def test_plural_s_suffix_sets_nns(token):
    assert _suffix_rules(token) == [token, "NNS"]


@pytest.mark.parametrize(
    ("token", "expected_tag"),
    [
        ("is", "NN"),
        ("this", "NN"),
        ("analysis", "NN"),
        ("class", "NN"),
        ("boss", "NN"),
    ],
)
def test_plural_s_exclusions_keep_default_tag(token, expected_tag):
    assert _suffix_rules(token) == [token, expected_tag]


@pytest.mark.parametrize(
    "token",
    [
        "readable",  # -able
        "musical",  # -al
        "beautiful",  # -ful
        "terrible",  # -ible
        "patient",  # -ient
        "childish",  # -ish
        "creative",  # -ive
        "careless",  # -less
        "artistic",  # -tic
        "famous",  # -ous
        "well-known",
        "mother-in-law",
        "state-of-the-art",
    ],
)
def test_adjective_suffixes_and_hyphens_set_jj(token):
    assert _suffix_rules(token) == [token, "JJ"]


@pytest.mark.parametrize("token", ["walked", "jumped", "played", "wanted"])
def test_ed_suffix_sets_vbn(token):
    assert _suffix_rules(token) == [token, "VBN"]


@pytest.mark.parametrize(
    "token",
    [
        "create",  # -ate
        "activate",  # -ate
        "simplify",  # -ify
        "classify",  # -ify
        "realise",  # -ise
        "organise",  # -ise
        "realize",  # -ize
        "organize",  # -ize
    ],
)
def test_ate_ify_ise_ize_suffixes_set_vbp(token):
    assert _suffix_rules(token) == [token, "VBP"]


@pytest.mark.parametrize(
    ("token", "expected_tag"),
    [
        ("re-running", "JJ"),  # -ing, then the hyphen rule
        ("over-ly", "JJ"),  # -ly, then the hyphen rule
        ("under-s", "JJ"),  # plural -s, then the hyphen rule
        ("re-created", "VBN"),  # hyphen rule, then -ed
        ("re-ate", "VBP"),  # hyphen rule, then -ate
        ("re-ify", "VBP"),  # hyphen rule, then -ify
        ("re-ise", "VBP"),  # hyphen rule, then -ise
        ("re-ize", "VBP"),  # hyphen rule, then -ize
        ("useless", "JJ"),  # -ss exclusion, then -less adjective rule
    ],
)
def test_overlapping_rules_use_last_matching_rule(token, expected_tag):
    assert _suffix_rules(token) == [token, expected_tag]


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (("cat", "NNP"), ["cat", "NNP"]),
        (("running", "NNP"), ["running", "VBG"]),
        (("cats", "NNP"), ["cats", "NNS"]),
        (("re-running", "NNP"), ["re-running", "JJ"]),
        (("re-created", "NNP"), ["re-created", "VBN"]),
        (("re-ate", "NNP"), ["re-ate", "VBP"]),
    ],
)
def test_tuple_input_applies_rules_and_final_tag_precedence(value, expected):
    assert _suffix_rules(value) == expected