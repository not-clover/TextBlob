from textblob._text import Parser


LEXICON = {"cats": "NNS", "sleep": "VBP", ".": "."}
TAGGED = "cats/NNS/B-NP/O sleep/VBP/B-VP/O"
PARSE_TAGS = ["word", "part-of-speech", "chunk", "preposition"]


def make_parser():
    return Parser(lexicon=LEXICON, language="en")


def test_parse_defaults_to_tokenizing_punctuation():
    result = make_parser().parse(
        "cats sleep.", tags=True, chunks=True, relations=False
    )

    assert str(result) == f"{TAGGED} ././O/O"
    assert result.tags == PARSE_TAGS


def test_parse_defaults_to_tagging_tokens():
    result = make_parser().parse(
        "cats sleep", tokenize=True, chunks=True, relations=False
    )

    assert result.tags == PARSE_TAGS
    assert str(result) == TAGGED


def test_parse_defaults_to_chunking_tokens():
    result = make_parser().parse(
        "cats sleep", tokenize=True, tags=True, relations=False
    )

    assert result.tags == PARSE_TAGS
    assert str(result) == TAGGED


def test_parse_defaults_to_omitting_relations():
    result = make_parser().parse("cats sleep", tokenize=True, tags=True, chunks=True)

    assert result.tags == PARSE_TAGS
    assert str(result) == TAGGED