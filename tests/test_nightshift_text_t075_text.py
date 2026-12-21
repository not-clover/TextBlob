"""Tests for find_prepositions() PNP tagging in textblob._text.

Focused on the branch where an initial PP is followed by another PP and
then an NP or a gerund: the second PP must be tagged I-PNP while the
``pp`` flag is still true, and subsequent non-PP tokens must follow the
normal transition (NP/gerund get I-PNP and clear the flag).
"""

from textblob._text import find_prepositions


def test_second_pp_receives_i_pnp_while_pp_is_true():
    chunked = [
        ["in", "IN", "B-PP"],
        ["of", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["house", "NN", "I-NP"],
    ]

    result = find_prepositions(chunked)

    assert result == [
        ["in", "IN", "B-PP", "B-PNP"],
        ["of", "IN", "B-PP", "I-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["house", "NN", "I-NP", "I-PNP"],
    ]
    # The second PP is the token that hits the ``pp``-true I-PNP branch.
    assert result[1][-1] == "I-PNP"


def test_second_pp_alone_after_initial_pp_receives_i_pnp():
    chunked = [
        ["in", "IN", "B-PP"],
        ["of", "IN", "B-PP"],
    ]

    assert find_prepositions(chunked) == [
        ["in", "IN", "B-PP", "B-PNP"],
        ["of", "IN", "B-PP", "I-PNP"],
    ]


def test_gerund_after_second_pp_gets_i_pnp_and_clears_pp():
    chunked = [
        ["in", "IN", "B-PP"],
        ["of", "IN", "B-PP"],
        ["walking", "VBG", "B-VP"],
        ["away", "RB", "B-ADVP"],
    ]

    result = find_prepositions(chunked)

    assert result == [
        ["in", "IN", "B-PP", "B-PNP"],
        ["of", "IN", "B-PP", "I-PNP"],
        ["walking", "VBG", "B-VP", "I-PNP"],
        ["away", "RB", "B-ADVP", "O"],
    ]


def test_past_participle_after_second_pp_gets_i_pnp():
    chunked = [
        ["in", "IN", "B-PP"],
        ["of", "IN", "B-PP"],
        ["broken", "VBN", "B-VP"],
    ]

    assert find_prepositions(chunked) == [
        ["in", "IN", "B-PP", "B-PNP"],
        ["of", "IN", "B-PP", "I-PNP"],
        ["broken", "VBN", "B-VP", "I-PNP"],
    ]


def test_pp_after_np_stays_o_once_pp_flag_is_false():
    """The NP clears ``pp``; a later PP must not receive I-PNP."""
    chunked = [
        ["in", "IN", "B-PP"],
        ["of", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["with", "IN", "B-PP"],
    ]

    result = find_prepositions(chunked)

    assert result == [
        ["in", "IN", "B-PP", "B-PNP"],
        ["of", "IN", "B-PP", "I-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["with", "IN", "B-PP", "O"],
    ]
    # Transition: the NP consumed the PNP and reset the pp state.
    assert result[2][-1] == "I-PNP"
    assert result[3][-1] == "O"


def test_non_chunk_token_after_second_pp_breaks_pnp_chain():
    chunked = [
        ["in", "IN", "B-PP"],
        ["of", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["quickly", "RB", "B-ADVP"],
        ["runs", "VBZ", "B-VP"],
    ]

    assert find_prepositions(chunked) == [
        ["in", "IN", "B-PP", "B-PNP"],
        ["of", "IN", "B-PP", "I-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["quickly", "RB", "B-ADVP", "O"],
        ["runs", "VBZ", "B-VP", "O"],
    ]