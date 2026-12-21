"""Tests for Morphology rule insertion, appending, and extending."""

import pytest

from textblob._text import Morphology


def make_morphology(*rule_lines):
    """Build a morphology whose lazy load reads rules from ``rule_lines``."""
    return Morphology(path="\n".join(rule_lines))


class TestMorphologyInsert:
    def test_untagged_rule_into_empty_morphology(self):
        morphology = Morphology()

        assert morphology.insert(0, "NN", "s") is None
        assert list(morphology) == [["s", "hassuf", "NN", "x"]]

    def test_untagged_rule_into_populated_morphology(self):
        morphology = make_morphology(
            "NN s fhassuf 1 NNS x",
            "RB ly fhassuf 1 RB x",
        )

        assert morphology.insert(1, "JJ", "er") is None
        assert list(morphology) == [
            ["NN", "s", "fhassuf", "1", "NNS", "x"],
            ["er", "hassuf", "JJ", "x"],
            ["RB", "ly", "fhassuf", "1", "RB", "x"],
        ]

    @pytest.mark.parametrize(
        ("tag", "affix", "expected"),
        [
            ("NN", "un-", ["un", "haspref", "NN", "x"]),
            # affix[+1:-0] is affix[1:0], so "-ly" loses its affix entirely.
            ("RB", "-ly", ["", "hassuf", "RB", "x"]),
            ("RB", "-ly-", ["ly", "char", "RB", "x"]),
        ],
    )
    def test_untagged_affix_shorthand(self, tag, affix, expected):
        morphology = Morphology()

        assert morphology.insert(0, tag, affix) is None
        assert list(morphology) == [expected]

    @pytest.mark.parametrize(
        ("tag", "affix", "cmd", "tagged", "expected"),
        [
            (
                "NNS",
                "s",
                "hassuf",
                "NN",
                ["NN", "s", "fhassuf", "NNS", "x"],
            ),
            (
                "NNS",
                "-s-",
                "hassuf",
                "NN",
                ["NN", "s", "fchar", "NNS", "x"],
            ),
            (
                "RB",
                "ly",
                "haspref",
                "JJ",
                ["JJ", "ly", "fhaspref", "RB", "x"],
            ),
        ],
    )
    def test_tagged_rule(self, tag, affix, cmd, tagged, expected):
        morphology = Morphology()

        assert morphology.insert(0, tag, affix, cmd, tagged) is None
        assert list(morphology) == [expected]


class TestMorphologyAppend:
    def test_append_to_empty_morphology(self):
        morphology = Morphology()

        assert morphology.append("NN", "s") is None
        assert list(morphology) == [["s", "hassuf", "NN", "x"]]

    def test_append_to_populated_morphology(self):
        morphology = make_morphology(
            "NN s fhassuf 1 NNS x",
            "RB ly fhassuf 1 RB x",
        )

        assert morphology.append("JJ", "er") is None
        assert list(morphology) == [
            ["NN", "s", "fhassuf", "1", "NNS", "x"],
            ["er", "hassuf", "JJ", "x"],
            ["RB", "ly", "fhassuf", "1", "RB", "x"],
        ]


class TestMorphologyExtend:
    def test_extend_none_is_noop(self):
        morphology = Morphology()

        assert morphology.extend(None) is None
        assert list(morphology) == []
        assert len(morphology) == 0

    def test_extend_empty_iterable_is_noop(self):
        morphology = Morphology()

        assert morphology.extend([]) is None
        assert list(morphology) == []
        assert len(morphology) == 0

    def test_extend_multiple_multi_argument_rules(self):
        morphology = make_morphology("NN s fhassuf 1 NNS x")
        rules = [
            ("RB", "ly"),
            ("JJ", "er", "haspref"),
            ("VB", "ed", "hassuf"),
        ]

        assert morphology.extend(rules) is None
        assert list(morphology) == [
            ["ly", "hassuf", "RB", "x"],
            ["er", "haspref", "JJ", "x"],
            ["ed", "hassuf", "VB", "x"],
            ["NN", "s", "fhassuf", "1", "NNS", "x"],
        ]