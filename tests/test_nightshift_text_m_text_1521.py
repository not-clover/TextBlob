from textblob._text import Parser as BaseParser
from textblob.en import parser as english_parser


TEXT = "cat"


def parse_english(**kwargs):
    kwargs.setdefault("tokenize", False)
    return english_parser.parse(TEXT, **kwargs)


class StubParser(BaseParser):
    """Parser with deterministic annotators, to test parse()'s control flow."""

    def __init__(self):
        super().__init__()
        self.calls = []

    def find_tags(self, tokens, **kwargs):
        self.calls.append("find_tags")
        return [[token, "TAG"] for token in tokens]

    def find_chunks(self, tokens, **kwargs):
        self.calls.append("find_chunks")
        return [token + ["CHUNK"] for token in tokens]

    def find_labels(self, tokens, **kwargs):
        self.calls.append("find_labels")
        return [token + ["REL"] for token in tokens]

    def find_lemmata(self, tokens, **kwargs):
        self.calls.append("find_lemmata")
        return [token + ["LEMMA"] for token in tokens]


class NoChunkerParser(StubParser):
    def find_chunks(self, tokens, **kwargs):
        raise AssertionError("find_chunks must not be called")


# --- line 1527: `if chunks or relations:` -------------------------------------


def test_chunker_runs_when_only_chunks_is_true():
    parser = StubParser()
    result = parser.parse(
        TEXT, tokenize=False, tags=False, chunks=True, relations=False, lemmata=False
    )
    assert result == "cat/TAG/CHUNK"
    assert parser.calls == ["find_tags", "find_chunks"]


def test_chunker_runs_when_only_relations_is_true():
    parser = StubParser()
    result = parser.parse(
        TEXT, tokenize=False, tags=False, chunks=False, relations=True, lemmata=False
    )
    assert result == "cat/TAG/CHUNK/REL"
    assert parser.calls == ["find_tags", "find_chunks", "find_labels"]


def test_chunker_is_skipped_when_chunks_and_relations_are_false():
    parser = NoChunkerParser()
    result = parser.parse(
        TEXT, tokenize=False, tags=True, chunks=False, relations=False, lemmata=False
    )
    assert result == "cat/TAG"
    assert parser.calls == ["find_tags"]


def test_real_parser_runs_chunker_when_only_chunks_is_true():
    result = parse_english(tags=False, chunks=True, relations=False, lemmata=False)
    assert result == "cat/NN/B-NP/O"


# --- line 1538: `if not collapse or split:` ----------------------------------


def test_collapse_false_returns_raw_token_lists():
    result = parse_english(
        tags=False, chunks=False, relations=False, lemmata=False, collapse=False
    )
    assert result == [[["cat"]]]


def test_split_true_returns_raw_token_lists():
    result = parse_english(
        tags=False, chunks=False, relations=False, lemmata=False, split=True
    )
    assert result == [[["cat"]]]


def test_collapse_true_and_split_false_returns_tagged_string():
    result = parse_english(
        tags=False,
        chunks=False,
        relations=False,
        lemmata=False,
        collapse=True,
        split=False,
    )
    assert result == "cat"
    assert result.tags == ["word"]