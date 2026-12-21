from textblob._text import Parser, TaggedString


def test_parse_without_tokenize_reads_newline_separated_raw_strings():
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


def test_parse_decodes_bytes_in_nested_lists_with_explicit_encoding():
    parsed = Parser().parse(
        [[b"caf\xe9", b"na\xefve"], [b"th\xe9"]],
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        encoding="latin-1",
        collapse=False,
    )

    assert parsed == [[["café"], ["naïve"]], [["thé"]]]


def test_parse_with_all_annotation_flags_disabled_wraps_each_word():
    parsed = Parser().parse(
        "alpha beta\ngamma",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=False,
    )

    assert parsed == [[["alpha"], ["beta"]], [["gamma"]]]
    assert parsed[0] == [["alpha"], ["beta"]]


def test_parse_with_collapse_false_returns_raw_nested_lists():
    parsed = Parser().parse(
        "alpha beta\ngamma",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=False,
    )

    assert parsed == [[["alpha"], ["beta"]], [["gamma"]]]


def test_parse_with_split_true_returns_raw_nested_lists():
    parsed = Parser().parse(
        "alpha beta\ngamma",
        tokenize=False,
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        split=True,
    )

    assert parsed == [[["alpha"], ["beta"]], [["gamma"]]]
