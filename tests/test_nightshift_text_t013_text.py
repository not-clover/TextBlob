"""Tests for the universal POS tag mapping in textblob._text."""

import pytest

from textblob._text import penntreebank2universal


@pytest.mark.parametrize(
    ("token", "tag"),
    [
        ("I", "PRP"),
        ("my", "PRP$"),
        ("who", "WP"),
        ("whose", "WP$"),
    ],
)
def test_pronoun_forms_map_to_pron_and_keep_token(token, tag):
    result = penntreebank2universal(token, tag)

    assert result == (token, "PR")
    assert result[0] is token


@pytest.mark.parametrize(
    ("token", "tag"),
    [
        ("the", "DT"),
        ("all", "PDT"),
        ("which", "WDT"),
        ("there", "EX"),
    ],
)
def test_determiner_forms_map_to_det_and_keep_token(token, tag):
    result = penntreebank2universal(token, tag)

    assert result == (token, "DT")
    assert result[0] is token


@pytest.mark.parametrize(
    ("token", "tag", "universal_tag"),
    [
        ("in", "IN", "PP"),
        ("42", "CD", "NO"),
        ("and", "CC", "CJ"),
    ],
)
def test_in_cd_and_cc_map_to_universal_tags_and_keep_token(
    token, tag, universal_tag
):
    result = penntreebank2universal(token, tag)

    assert result == (token, universal_tag)
    assert result[0] is token