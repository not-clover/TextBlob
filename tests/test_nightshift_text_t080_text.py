from textblob._text import Parser, TaggedString


def make_parser():
    return Parser()


def test_parse_tokenize_false_splits_raw_string_on_newlines():
    parser = make_parser()

    result = parser.parse(
        "first line\nsecond line",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=False,
    )

    assert result == [
        [["first"], ["line"]],
        [["second"], ["line"]],
    ]


def test_parse_decodes_nested_bytes_with_explicit_encoding():
    parser = make_parser()

    result = parser.parse(
        [[b"caf\xe9", b"na\xefve"]],
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        encoding="latin-1",
        collapse=False,
    )

    assert result == [[["café"], ["naïve"]]]


def test_parse_with_all_annotations_disabled_wraps_each_word():
    parser = make_parser()

    result = parser.parse(
        "word",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=False,
    )

    assert result == [[["word"]]]
    assert result[0] == [["word"]]


def test_parse_collapse_false_returns_nested_lists():
    parser = make_parser()

    result = parser.parse(
        "hello world",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=False,
    )

    assert result == [[["hello"], ["world"]]]


def test_parse_split_true_returns_nested_lists():
    parser = make_parser()

    result = parser.parse(
        "hello world",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        split=True,
    )

    assert result == [[["hello"], ["world"]]]


def test_parse_default_collapses_newline_separated_input():
    parser = make_parser()

    result = parser.parse(
        "first line\nsecond line",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
    )

    assert isinstance(result, TaggedString)
    assert result.tags == ["word"]
    assert str(result) == "first line\nsecond line"