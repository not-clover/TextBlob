"""Regression tests for default handling in textblob._text rules."""

from textblob._text import Morphology, Rules


MORPHOLOGY_COMMANDS = (
    "char",
    "haspref",
    "hassuf",
    "addpref",
    "addsuf",
    "deletepref",
    "deletesuf",
    "goodleft",
    "goodright",
)


def test_rules_defaults_cmd_to_an_empty_dict():
    rules = Rules(lexicon={"cat": "NN"})

    assert rules.cmd == {}


def test_rules_defaults_lexicon_to_an_empty_dict():
    rules = Rules(cmd={"hassuf": True})

    assert rules.lexicon == {}


def test_morphology_preserves_the_supplied_lexicon():
    lexicon = {"cat": "NN"}

    morphology = Morphology(lexicon=lexicon)

    assert morphology.lexicon is lexicon


def test_morphology_enables_all_rule_commands_by_default():
    expected = {command: True for command in MORPHOLOGY_COMMANDS}
    expected.update({"f" + command: True for command in MORPHOLOGY_COMMANDS})

    morphology = Morphology()

    assert morphology.cmd == expected
