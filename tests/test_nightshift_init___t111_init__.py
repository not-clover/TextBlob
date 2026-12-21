from unittest import mock

import pytest

from textblob import en
from textblob._text import CHUNK, PNP, POS, WORD


class Stringable:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return self.value


@pytest.fixture
def stringable():
    return Stringable("hello world")


def test_tokenize_coerces_to_str_and_forwards_arguments(stringable):
    parser = mock.Mock()
    parser.find_tokens.return_value = ["hello world"]
    marker = object()

    with mock.patch.object(en, "parser", parser):
        result = en.tokenize(stringable, marker, punctuation=";")

    assert result == ["hello world"]
    parser.find_tokens.assert_called_once_with("hello world", marker, punctuation=";")


def test_parsetree_coerces_to_str_and_builds_text_from_parse_result(stringable):
    parse = mock.Mock(return_value="parsed text")
    text_instance = mock.Mock(name="TextInstance")
    text_class = mock.Mock(return_value=text_instance)
    marker = object()

    with (
        mock.patch.object(en, "parse", parse),
        mock.patch.object(en, "Text", text_class, create=True),
    ):
        result = en.parsetree(stringable, marker, tokenize=False)

    assert result is text_instance
    parse.assert_called_once_with("hello world", marker, tokenize=False)
    text_class.assert_called_once_with("parsed text")


def test_split_defaults_to_word_pos_chunk_pnp_when_token_is_none(stringable):
    text_instance = mock.Mock(name="TextInstance")
    text_class = mock.Mock(return_value=text_instance)

    with mock.patch.object(en, "Text", text_class, create=True):
        result = en.split(stringable)

    assert result is text_instance
    text_class.assert_called_once_with(
        "hello world", [WORD, POS, CHUNK, PNP]
    )
    assert text_class.call_args.args[1] == [
        "word",
        "part-of-speech",
        "chunk",
        "preposition",
    ]


@pytest.mark.parametrize(
    "token",
    [
        [WORD, POS],
        [],
        ("custom",),
    ],
)
def test_split_honors_explicit_token_without_substituting_defaults(stringable, token):
    text_instance = mock.Mock(name="TextInstance")
    text_class = mock.Mock(return_value=text_instance)

    with mock.patch.object(en, "Text", text_class, create=True):
        result = en.split(stringable, token)

    assert result is text_instance
    text_class.assert_called_once_with("hello world", token)
    assert text_class.call_args.args[1] is token