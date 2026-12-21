"""Tests for the compatibility helpers in :mod:`textblob.en`."""

from unittest import mock

import textblob.en as en
from textblob._text import CHUNK, PNP, POS, WORD


class _Stringable:
    def __str__(self):
        return "coerced value"


def test_tokenize_stringifies_input_and_forwards_arguments():
    with mock.patch.object(en, "parser") as parser:
        parser.find_tokens.return_value = ["tokenized"]
        result = en.tokenize(_Stringable(), "arg", keyword="value")

    assert result == ["tokenized"]
    parser.find_tokens.assert_called_once_with(
        "coerced value", "arg", keyword="value"
    )


def test_parsetree_stringifies_input_and_forwards_arguments():
    text_instance = object()
    with (
        mock.patch.object(en, "parse", return_value="parsed result") as parse,
        mock.patch.object(
            en, "Text", create=True, return_value=text_instance
        ) as text_cls,
    ):
        result = en.parsetree(_Stringable(), "arg", keyword="value")

    parse.assert_called_once_with("coerced value", "arg", keyword="value")
    text_cls.assert_called_once_with("parsed result")
    assert result is text_instance


def test_split_uses_default_token_spec_when_token_is_none():
    text_instance = object()
    with mock.patch.object(
        en, "Text", create=True, return_value=text_instance
    ) as text_cls:
        result = en.split(_Stringable())

    text_cls.assert_called_once_with("coerced value", [WORD, POS, CHUNK, PNP])
    assert result is text_instance


def test_split_honors_an_explicit_token_spec():
    token = [POS, WORD]
    with mock.patch.object(en, "Text", create=True, return_value="parsed") as text_cls:
        result = en.split("raw text", token)

    text_cls.assert_called_once_with("raw text", token)
    assert text_cls.call_args.args[1] is token
    assert result == "parsed"