import pytest

from textblob._text import Morphology


def test_apply_skips_f_rule_when_original_tag_differs():
    rules = Morphology()
    rules.insert(0, "NNS", "s", tagged="NN")

    token = ["cats", "VB"]

    assert rules.apply(token) == ["cats", "VB"]


def test_apply_applies_f_rule_when_original_tag_matches():
    rules = Morphology()
    rules.insert(0, "NNS", "s", tagged="NN")

    token = ["cats", "NN"]

    assert rules.apply(token) == ["cats", "NNS"]


@pytest.mark.parametrize(
    ("affix", "stored_affix", "cmd"),
    [
        ("-x-", "x", "char"),
        ("-x", "", "hassuf"),
        ("x-", "x", "haspref"),
    ],
)
def test_insert_stores_rule_shape(affix, stored_affix, cmd):
    rules = Morphology()

    rules.insert(0, "NNS", affix)

    assert rules[0] == [stored_affix, cmd, "NNS", "x"]


@pytest.mark.parametrize(
    ("affix", "stored_affix", "cmd"),
    [
        ("-x-", "x", "char"),
        ("-x", "", "hassuf"),
        ("x-", "x", "haspref"),
    ],
)
def test_insert_tagged_stores_f_rule_shape(affix, stored_affix, cmd):
    rules = Morphology()

    rules.insert(0, "NNS", affix, tagged=True)

    assert rules[0] == [True, stored_affix, "f" + cmd, "NNS", "x"]