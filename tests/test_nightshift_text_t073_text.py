import re

import pytest

import textblob._text as text_module
from textblob._text import find_chunks


@pytest.mark.parametrize("conjunction", ["CC", "CJ"])
def test_match_starting_with_conjunction_starts_chunk_on_next_token(conjunction):
    tagged = [["and", conjunction], ["big", "JJ"], ["dogs", "NN"]]

    assert find_chunks(tagged) == [
        ["and", conjunction, "O"],
        ["big", "JJ", "B-NP"],
        ["dogs", "NN", "I-NP"],
    ]


@pytest.mark.parametrize("conjunction", ["CC", "CJ"])
def test_conjunction_alone_before_noun_leaves_conjunction_outside_chunk(conjunction):
    tagged = [["and", conjunction], ["dogs", "NN"]]

    assert find_chunks(tagged) == [
        ["and", conjunction, "O"],
        ["dogs", "NN", "B-NP"],
    ]


@pytest.mark.parametrize("conjunction", ["KON", "Conj(neven)"])
def test_match_starting_with_other_conjunction_tags_starts_chunk_on_next_token(
    monkeypatch, conjunction
):
    # The built-in NP rule only mentions CC/CJ, so supply a rule that can
    # produce a match beginning with these conjunction tags.
    rule = re.compile(
        r"((DT|CD|CC|CJ|KON|Conj\(neven\))/)*((RB|JJ)/)*((NN)/)+"
    )
    monkeypatch.setattr(
        text_module,
        "CHUNKS",
        [[("NP", rule)], text_module.CHUNKS[1]],
    )
    tagged = [["and", conjunction], ["big", "JJ"], ["dogs", "NN"]]

    assert find_chunks(tagged) == [
        ["and", conjunction, "O"],
        ["big", "JJ", "B-NP"],
        ["dogs", "NN", "I-NP"],
    ]


def test_non_conjunction_match_start_is_unchanged():
    tagged = [["big", "JJ"], ["dogs", "NN"]]

    assert find_chunks(tagged) == [
        ["big", "JJ", "B-NP"],
        ["dogs", "NN", "I-NP"],
    ]


def test_rb_b_np_before_non_jj_token_is_corrected():
    tagged = [["very", "RB"], ["dog", "NN"]]

    assert find_chunks(tagged) == [
        ["very", "RB", "B-ADVP"],
        ["dog", "NN", "B-NP"],
    ]


def test_rb_b_np_before_jj_token_is_unchanged():
    tagged = [["very", "RB"], ["nice", "JJ"], ["dog", "NN"]]

    assert find_chunks(tagged) == [
        ["very", "RB", "B-NP"],
        ["nice", "JJ", "I-NP"],
        ["dog", "NN", "I-NP"],
    ]


def test_rb_b_np_on_final_token_is_unchanged(monkeypatch):
    # Built-in NP rules always end in a noun, so a final RB can only carry
    # B-NP with a rule that allows it; use such a rule to reach the guard.
    monkeypatch.setattr(
        text_module,
        "CHUNKS",
        [[("NP", re.compile(r"((RB|JJ)/)+"))], text_module.CHUNKS[1]],
    )
    tagged = [["very", "RB"]]

    assert find_chunks(tagged) == [["very", "RB", "B-NP"]]