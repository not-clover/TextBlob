"""Regression tests for negation and modifier handling in Sentiment.assessments."""

from textblob.en import sentiment


def test_assessments_defaults_to_applying_negation():
    assert sentiment.assessments([("not", None), ("good", None)]) == [
        (["not", "good"], 0.7 * -0.5, 0.6000000000000001, None)
    ]


def test_assessments_applies_a_preceding_modifier():
    assert sentiment.assessments([("very", "RB"), ("good", None)]) == [
        (["very", "good"], 0.7 * 1.3, 0.7800000000000001, None)
    ]
