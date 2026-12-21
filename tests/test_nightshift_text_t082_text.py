from textblob._text import Parser, TaggedString


def test_parse_tokenize_false_splits_newline_separated_raw_string():
    parsed = Parser().parse(
        "first line\nsecond line",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
    )

    assert isinstance(parsed, TaggedString)
    assert parsed == "first line\nsecond line"
    assert parsed.tags == ["word"]
    assert parsed.split() == [
        [["first"], ["line"]],
        [["second"], ["line"]],
    ]


def test_parse_decodes_bytes_in_nested_list_with_explicit_encoding():
    parsed = Parser().parse(
        [[b"\xff\xfeh\x00i\x00"]],
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        encoding="utf-16",
        collapse=False,
    )

    assert parsed == [[["hi"]]]


def test_parse_with_all_annotation_flags_disabled_returns_word_only_tokens():
    parsed = Parser().parse(
        "word",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=False,
    )

    assert parsed == [[["word"]]]
    assert parsed[0] == [["word"]]


def test_parse_collapse_false_returns_nested_lists():
    parsed = Parser().parse(
        "one two",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=False,
    )

    assert parsed == [[["one"], ["two"]]]


def test_parse_split_true_returns_nested_lists():
    parsed = Parser().parse(
        "one two",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        split=True,
    )

    assert parsed == [[["one"], ["two"]]]