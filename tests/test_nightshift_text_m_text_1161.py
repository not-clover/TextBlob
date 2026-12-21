import pytest

from textblob._text import _suffix_rules


@pytest.mark.parametrize(
    "token",
    [
        "readable",  # -able
        "national",  # -al
        "hopeful",  # -ful
        "terrible",  # -ible
        "patient",  # -ient
        "childish",  # -ish
        "active",  # -ive
        "hopeless",  # -less
        "romantic",  # -tic
        "dangerous",  # -ous
    ],
)
def test_adjective_suffix_alone_sets_jj(token):
    assert _suffix_rules(token) == [token, "JJ"]


@pytest.mark.parametrize(
    "token",
    [
        "well-known",
        "state-of-the-art",
        "mother-in-law",
    ],
)
def test_hyphen_alone_sets_jj(token):
    assert _suffix_rules(token) == [token, "JJ"]


def test_no_matching_suffix_or_hyphen_keeps_default_tag():
    assert _suffix_rules("cat") == ["cat", "NN"]


def test_token_tag_pair_input_keeps_exact_result_shape():
    assert _suffix_rules(["readable", "NN"]) == ["readable", "JJ"]
