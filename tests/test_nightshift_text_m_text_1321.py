"""Regression tests for the phrase chunker in textblob._text.find_chunks."""

from textblob._text import find_chunks


def test_noun_phrase_gets_bio_chunk_tags():
    """Chunk span length must add to the start offset (line 1334),
    only not-yet-chunked tokens may be tagged (line 1337), and a
    non-adverb B-NP must not be rewritten by post-processing (line 1352)."""
    tagged = [["The", "DT"], ["cat", "NN"]]

    assert find_chunks(tagged) == [
        ["The", "DT", "B-NP"],
        ["cat", "NN", "I-NP"],
    ]


def test_leading_conjunction_is_left_outside_chunk():
    """A conjunction at the start of a match is skipped, not tagged (line 1339)."""
    tagged = [["and", "CC"], ["cats", "NNS"]]

    assert find_chunks(tagged) == [
        ["and", "CC", "O"],
        ["cats", "NNS", "B-NP"],
    ]


def test_conjunction_inside_chunk_is_not_treated_as_chunk_start():
    """Only the token at the match start may trigger the conjunction skip
    (line 1339); a conjunction in the middle keeps its I-NP tag."""
    tagged = [["cats", "NNS"], ["and", "CC"], ["dogs", "NNS"]]

    assert find_chunks(tagged) == [
        ["cats", "NNS", "B-NP"],
        ["and", "CC", "I-NP"],
        ["dogs", "NNS", "I-NP"],
    ]


def test_adverb_before_pronoun_is_corrected_to_adverb_phrase():
    """Post-processing turns RB + B-NP into B-ADVP + B-NP (line 1352)."""
    tagged = [["Perhaps", "RB"], ["you", "PRP"]]

    assert find_chunks(tagged) == [
        ["Perhaps", "RB", "B-ADVP"],
        ["you", "PRP", "B-NP"],
    ]