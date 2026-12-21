"""Tests for Context rule insertion in textblob._text."""

from textblob._text import Context


def test_context_append_to_empty_list():
    context = Context()

    result = context.append("NN", "NNS", "curwd", "cat")

    assert result is None
    assert list(context) == [["NN", "NNS", "curwd", "cat", ""]]


def test_context_append_to_populated_list_inserts_before_last_rule():
    context = Context(path="NN NNS curwd cat")

    result = context.append("VB", "VBD", "prevtag", "TO")

    assert result is None
    assert list(context) == [
        ["VB", "VBD", "prevtag", "TO", ""],
        ["NN", "NNS", "curwd", "cat"],
    ]


def test_context_extend_none_leaves_empty_list_unchanged():
    context = Context()

    assert context.extend(None) is None
    assert list(context) == []


def test_context_extend_none_leaves_populated_list_unchanged():
    context = Context(path="NN NNS curwd cat")
    assert list(context) == [["NN", "NNS", "curwd", "cat"]]

    assert context.extend(None) is None
    assert list(context) == [["NN", "NNS", "curwd", "cat"]]


def test_context_extend_unpacks_rule_tuples_and_preserves_insert_order():
    context = Context(path="NN NNS curwd cat")
    rules = [
        ("NN", "NNS", "curwd", "cat"),
        ("VB", "VBD", "nexttag", "TO", "marker"),
        ("JJ", "JJR", "prevtag", "RBR"),
    ]

    result = context.extend(rules)

    assert result is None
    assert list(context) == [
        ["NN", "NNS", "curwd", "cat", ""],
        ["VB", "VBD", "nexttag", "TO", "marker"],
        ["JJ", "JJR", "prevtag", "RBR", ""],
        ["NN", "NNS", "curwd", "cat"],
    ]