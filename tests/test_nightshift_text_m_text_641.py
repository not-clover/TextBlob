"""Regression tests for Context command registration in textblob._text."""

from textblob._text import Context, Lexicon

CONTEXT_COMMANDS = (
    "prevtag",
    "nexttag",
    "prev2tag",
    "next2tag",
    "prev1or2tag",
    "next1or2tag",
    "prev1or2or3tag",
    "next1or2or3tag",
    "surroundtag",
    "curwd",
    "prevwd",
    "nextwd",
    "prev1or2wd",
    "next1or2wd",
    "next1or2or3wd",
    "prev1or2or3wd",
    "prevwdtag",
    "nextwdtag",
    "wdprevtag",
    "wdnexttag",
    "wdand2aft",
    "wdand2tagbfr",
    "wdand2tagaft",
    "lbigram",
    "rbigram",
    "prevbigram",
    "nextbigram",
)


def test_context_cmd_maps_every_command_to_true():
    context = Context()

    assert context.cmd == dict.fromkeys(CONTEXT_COMMANDS, True)
    assert all(value is True for value in context.cmd.values())


def test_context_cmd_maps_every_command_to_true_with_custom_lexicon():
    lexicon = {"known": "NN"}
    context = Context(lexicon=lexicon, path="context-rules.txt")

    assert context.lexicon is lexicon
    assert context.path == "context-rules.txt"
    assert context.cmd == dict.fromkeys(CONTEXT_COMMANDS, True)
    assert all(value is True for value in context.cmd.values())


def test_lexicon_builds_context_with_all_commands_enabled():
    lexicon = Lexicon()

    assert lexicon.context.cmd == dict.fromkeys(CONTEXT_COMMANDS, True)
    assert all(value is True for value in lexicon.context.cmd.values())