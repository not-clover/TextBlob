from textblob._text import Parser, TaggedString


class RecordingParser(Parser):
    """Parser that records label/lemma inputs and adds deterministic annotations."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_calls = []
        self.lemma_calls = []

    def find_labels(self, tokens, **kwargs):
        self.label_calls.append([list(token) for token in tokens])
        return [token + ["REL"] for token in tokens]

    def find_lemmata(self, tokens, **kwargs):
        self.lemma_calls.append([list(token) for token in tokens])
        return super().find_lemmata(tokens, **kwargs)


def make_parser():
    return RecordingParser(lexicon={"Cats": "NNS", "purr": "VBP"})


def test_relations_and_lemmata_are_combined_in_tag_format_order():
    parser = make_parser()

    parsed = parser.parse("Cats purr", tokenize=False, relations=True, lemmata=True)

    assert isinstance(parsed, TaggedString)
    assert parsed == "Cats/NNS/B-NP/O/REL/cats purr/VBP/B-VP/O/REL/purr"
    assert parsed.tags == [
        "word",
        "part-of-speech",
        "chunk",
        "preposition",
        "relation",
        "lemma",
    ]
    assert parser.label_calls == [
        [
            ["Cats", "NNS", "B-NP", "O"],
            ["purr", "VBP", "B-VP", "O"],
        ]
    ]
    assert parser.lemma_calls == [
        [
            ["Cats", "NNS", "B-NP", "O", "REL"],
            ["purr", "VBP", "B-VP", "O", "REL"],
        ]
    ]


def test_relations_only_appends_relation_and_skips_lemmata():
    parser = make_parser()

    parsed = parser.parse("Cats purr", tokenize=False, relations=True, lemmata=False)

    assert parsed == "Cats/NNS/B-NP/O/REL purr/VBP/B-VP/O/REL"
    assert parsed.tags == [
        "word",
        "part-of-speech",
        "chunk",
        "preposition",
        "relation",
    ]
    assert len(parser.label_calls) == 1
    assert parser.lemma_calls == []


def test_lemmata_only_appends_lemma_and_skips_relations():
    parser = make_parser()

    parsed = parser.parse("Cats purr", tokenize=False, relations=False, lemmata=True)

    assert parsed == "Cats/NNS/B-NP/O/cats purr/VBP/B-VP/O/purr"
    assert parsed.tags == [
        "word",
        "part-of-speech",
        "chunk",
        "preposition",
        "lemma",
    ]
    assert parser.label_calls == []
    assert len(parser.lemma_calls) == 1