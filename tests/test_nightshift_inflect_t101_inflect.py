from textblob.en.inflect import ADJECTIVE, NOUN, pluralize


def test_adjective_inflects_indefinite_article_group_zero():
    assert pluralize("this", pos=ADJECTIVE) == "these"


def test_adjective_inflects_possessive_adjective_group_one():
    assert pluralize("my", pos=ADJECTIVE) == "our"


def test_adjective_does_not_inflect_irregular_noun_group():
    assert pluralize("child", pos=ADJECTIVE) == "child"


def test_noun_still_inflects_irregular_noun_group():
    assert pluralize("child", pos=NOUN) == "children"