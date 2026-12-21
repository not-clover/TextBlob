from textblob._text import Rules


def test_rules_defaults_have_independent_empty_lexicon_and_cmd():
    first = Rules()
    second = Rules()

    assert first.lexicon == {}
    assert first.cmd == {}
    assert first.lexicon is not first.cmd
    assert first.lexicon is not second.lexicon
    assert first.cmd is not second.cmd


def test_rules_keeps_explicit_lexicon_and_cmd_objects():
    lexicon = {"cats": "NNS"}
    cmd = {"suffix": "s"}

    rules = Rules(lexicon=lexicon, cmd=cmd)

    assert rules.lexicon is lexicon
    assert rules.cmd is cmd


def test_apply_returns_the_supplied_token_unchanged():
    token = "cats"
    rules = Rules()

    result = rules.apply(token)

    assert result is token
    assert result == "cats"


def test_apply_returns_the_supplied_list_unchanged():
    tokens = ["The", "cats", "sleep"]
    rules = Rules()

    result = rules.apply(tokens)

    assert result is tokens
    assert result == ["The", "cats", "sleep"]
