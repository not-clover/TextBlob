"""Unit tests for ``Context.apply`` bigram context rules.

Covers lines 721-722 of ``src/textblob/_text.py``::

    or (cmd == "prevbigram" and x == t[i - 2][1] and y == t[i - 1][1])
    or (cmd == "nextbigram" and x == t[i + 1][1] and y == t[i + 2][1])

The tests assert exact tagging results so that weakening either ``and`` to
``or``, negating a comparison, or swapping the look-ahead/look-behind offsets
changes the result and fails.
"""

from textblob._text import Context


def apply_rule(tokens, *rule):
    """Apply a single contextual rule to ``tokens`` and return the result."""
    context = Context()
    context.append(*rule)
    return context.apply([list(token) for token in tokens])


def test_prevbigram_retags_when_both_preceding_tags_match():
    # x is the tag two words back, y the tag one word back.
    tokens = [
        ["w0", "DT"],
        ["w1", "JJ"],
        ["w2", "NN"],
        ["w3", "NN"],
        ["w4", "CC"],
    ]
    result = apply_rule(tokens, "NN", "VB", "prevbigram", "DT", "JJ")
    assert result == [
        ["w0", "DT"],
        ["w1", "JJ"],
        ["w2", "VB"],
        ["w3", "NN"],
        ["w4", "CC"],
    ]


def test_prevbigram_does_not_fire_when_two_back_tag_differs():
    # The word one position back is tagged y, but the word two positions back
    # is not tagged x.  An ``and`` -> ``or`` on the second condition would
    # incorrectly retag w1 here.
    tokens = [
        ["w0", "JJ"],
        ["w1", "NN"],
        ["w2", "NN"],
        ["w3", "CC"],
    ]
    result = apply_rule(tokens, "NN", "VB", "prevbigram", "DT", "JJ")
    assert result == [
        ["w0", "JJ"],
        ["w1", "NN"],
        ["w2", "NN"],
        ["w3", "CC"],
    ]


def test_nextbigram_retags_when_both_following_tags_match():
    # x is the tag one word ahead, y the tag two words ahead.
    tokens = [
        ["w0", "RB"],
        ["w1", "CC"],
        ["w2", "NN"],
        ["w3", "DT"],
        ["w4", "JJ"],
        ["w5", "NN"],
        ["w6", "VB"],
        ["w7", "JJ"],
    ]
    result = apply_rule(tokens, "NN", "VB", "nextbigram", "DT", "JJ")
    assert result == [
        ["w0", "RB"],
        ["w1", "CC"],
        ["w2", "VB"],
        ["w3", "DT"],
        ["w4", "JJ"],
        ["w5", "NN"],
        ["w6", "VB"],
        ["w7", "JJ"],
    ]