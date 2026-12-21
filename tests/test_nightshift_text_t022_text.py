from textblob._text import Rules


def test_rules_defaults_are_empty_dicts():
    rules = Rules()

    assert type(rules.lexicon) is dict
    assert rules.lexicon == {}
    assert type(rules.cmd) is dict
    assert rules.cmd == {}
    assert rules.lexicon is not rules.cmd


def test_rules_default_dicts_are_independent_between_instances():
    first = Rules()
    second = Rules()

    assert first.lexicon is not second.lexicon
    assert first.cmd is not second.cmd

    first.lexicon["cat"] = "NN"
    first.cmd["suffix"] = "s"

    assert first.lexicon == {"cat": "NN"}
    assert first.cmd == {"suffix": "s"}
    assert second.lexicon == {}
    assert second.cmd == {}


def test_rules_explicit_constructor_values_are_preserved():
    lexicon = {"cat": "NN"}
    cmd = {"hassuf": (1, "NNS")}

    rules = Rules(lexicon=lexicon, cmd=cmd)

    assert rules.lexicon is lexicon
    assert rules.lexicon == {"cat": "NN"}
    assert rules.cmd is cmd
    assert rules.cmd == {"hassuf": (1, "NNS")}


def test_rules_apply_returns_the_supplied_token_unchanged():
    rules = Rules()
    token = "running"

    result = rules.apply(token)

    assert result is token
    assert result == "running"


def test_rules_apply_returns_the_supplied_list_unchanged():
    rules = Rules()
    tokens = ["the", "cat", "sat"]

    result = rules.apply(tokens)

    assert result is tokens
    assert result == ["the", "cat", "sat"]
