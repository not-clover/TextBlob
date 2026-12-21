import pytest

from textblob._text import Parser, TaggedString


@pytest.fixture
def parser():
    return Parser()


def test_parse_tokenize_false_keeps_newline_separated_sentences(parser):
    parsed = parser.parse(
        "hello world\nsecond line",
        tokenize=False,
        tags=False,
        chunks=False,
    )

    assert isinstance(parsed, TaggedString)
    assert parsed == "hello world\nsecond line"
    assert parsed.tags == ["word"]
    assert parsed.language is None


def test_parse_decodes_nested_bytes_with_explicit_encoding(parser):
    parsed = parser.parse(
        [[b"caf\xe9", b"na\xefve"]],
        tokenize=False,
        tags=False,
        chunks=False,
        encoding="latin-1",
        collapse=False,
    )

    assert parsed == [[["café"], ["naïve"]]]


@pytest.mark.parametrize("flag", ["collapse", "split"])
def test_parse_all_annotations_disabled_returns_word_lists(parser, flag):
    kwargs = {"collapse": False} if flag == "collapse" else {"split": True}

    parsed = parser.parse(
        "hello\nworld",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        **kwargs,
    )

    assert parsed == [[["hello"]], [["world"]]]


def test_parse_all_annotations_disabled_collapses_to_plain_tagged_string(parser):
    parsed = parser.parse(
        "hello/world",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
    )

    assert isinstance(parsed, TaggedString)
    assert parsed == "hello&slash;world"
    assert parsed.tags == ["word"]


def test_parse_tokenize_false_defaults_still_annotate(parser):
    parsed = parser.parse(
        "the cat\nthe dog",
        tokenize=False,
        chunks=False,
        collapse=False,
    )

    assert parsed == [
        [["the", "NN"], ["cat", "NN"]],
        [["the", "NN"], ["dog", "NN"]],
    ]
