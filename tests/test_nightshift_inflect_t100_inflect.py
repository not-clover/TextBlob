from textblob.en.inflect import ADJECTIVE, NOUN, pluralize


def test_adjective_pluralize_uses_only_rule_groups_zero_and_one():
    assert pluralize("my", pos=ADJECTIVE) == "our"

    assert pluralize("child", pos=ADJECTIVE) == "child"
    assert pluralize("child", pos=NOUN) == "children"
