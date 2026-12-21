import pytest

from textblob._text import Morphology


@pytest.mark.parametrize(
    ("affix", "expected_rule"),
    [
        ("-x-", ["x", "char", "NNS", "x"]),
        ("-x", ["", "hassuf", "NNS", "x"]),
        ("x-", ["x", "haspref", "NNS", "x"]),
    ],
)
def test_insert_normalizes_affix_and_stores_rule_shape(affix, expected_rule):
    morphology = Morphology()

    morphology.insert(0, "NNS", affix)

    assert list(morphology) == [expected_rule]


@pytest.mark.parametrize(
    ("affix", "expected_rule"),
    [
        ("-x-", ["NN", "x", "fchar", "NNS", "x"]),
        ("-x", ["NN", "", "fhassuf", "NNS", "x"]),
        ("x-", ["NN", "x", "fhaspref", "NNS", "x"]),
    ],
)
def test_insert_tagged_stores_f_rule_shape(affix, expected_rule):
    morphology = Morphology()

    morphology.insert(0, "NNS", affix, tagged="NN")

    assert list(morphology) == [expected_rule]


def test_apply_f_rule_changes_tag_when_original_tag_matches():
    morphology = Morphology()
    morphology.insert(0, "NNS", "s", cmd="hassuf", tagged="NN")
    token = ["cats", "NN"]

    assert morphology.apply(token) == ["cats", "NNS"]


def test_apply_f_rule_skips_when_original_tag_differs():
    morphology = Morphology()
    morphology.insert(0, "NNS", "s", cmd="hassuf", tagged="NN")
    token = ["cats", "VB"]

    assert morphology.apply(token) == ["cats", "VB"]