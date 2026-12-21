from unittest import mock

import textblob.en as en
from textblob.en import CHUNK, PNP, POS, WORD


class Stringifiable:
    def __str__(self):
        return "coerced text"


def test_tokenize_coerces_to_str_and_forwards_arguments():
    expected = ["coerced text"]
    with mock.patch.object(en, "parser") as parser:
        parser.find_tokens.return_value = expected

        result = en.tokenize(Stringifiable(), "extra", option=True)

    assert result is expected
    parser.find_tokens.assert_called_once_with("coerced text", "extra", option=True)


def test_parsetree_coerces_to_str_and_wraps_parse_result():
    parse_result = object()
    expected = object()
    with (
        mock.patch.object(en, "parse") as parse,
        mock.patch.object(en, "Text", create=True) as text,
    ):
        parse.return_value = parse_result
        text.return_value = expected

        result = en.parsetree(Stringifiable(), "extra", option=True)

    assert result is expected
    parse.assert_called_once_with("coerced text", "extra", option=True)
    text.assert_called_once_with(parse_result)


def test_split_defaults_token_to_all_token_types_when_none():
    expected = object()
    with mock.patch.object(en, "Text", create=True) as text:
        text.return_value = expected

        result = en.split(Stringifiable())

    assert result is expected
    text.assert_called_once_with("coerced text", [WORD, POS, CHUNK, PNP])


def test_split_honors_an_explicit_token_specification():
    token = [WORD, POS]
    expected = object()
    with mock.patch.object(en, "Text", create=True) as text:
        text.return_value = expected
        result = en.split("hello", token)

    assert result is expected
    text.assert_called_once_with("hello", token)


def test_split_honors_an_empty_token_specification():
    expected = object()
    with mock.patch.object(en, "Text", create=True) as text:
        text.return_value = expected
        result = en.split("hello", [])

    assert result is expected
    text.assert_called_once_with("hello", [])