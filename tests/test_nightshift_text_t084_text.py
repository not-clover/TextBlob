from textblob._text import Parser, TaggedString


class RecordingParser(Parser):
    """Parser with deterministic tag/chunk output and recording label/lemma methods."""

    def __init__(self):
        super().__init__()
        self.calls = []

    def find_tags(self, tokens, **kwargs):
        return [[token, "NN"] for token in tokens]

    def find_chunks(self, tokens, **kwargs):
        return [token + ["B-NP", "O"] for token in tokens]

    def find_labels(self, tokens, **kwargs):
        self.calls.append(("labels", [list(token) for token in tokens]))
        return [token + ["SBJ"] for token in tokens]

    def find_lemmata(self, tokens, **kwargs):
        self.calls.append(("lemmata", [list(token) for token in tokens]))
        return [token + [token[0].lower()] for token in tokens]


def test_relations_and_lemmata_invoke_recorders_in_combined_tag_order():
    parser = RecordingParser()

    result = parser.parse(
        "Cats chase", tokenize=False, relations=True, lemmata=True
    )

    assert isinstance(result, TaggedString)
    assert str(result) == "Cats/NN/B-NP/O/SBJ/cats chase/NN/B-NP/O/SBJ/chase"
    assert result.tags == [
        "word",
        "part-of-speech",
        "chunk",
        "preposition",
        "relation",
        "lemma",
    ]
    assert parser.calls == [
        (
            "labels",
            [
                ["Cats", "NN", "B-NP", "O"],
                ["chase", "NN", "B-NP", "O"],
            ],
        ),
        (
            "lemmata",
            [
                ["Cats", "NN", "B-NP", "O", "SBJ"],
                ["chase", "NN", "B-NP", "O", "SBJ"],
            ],
        ),
    ]


def test_relations_true_invokes_labeler_without_lemmatizer():
    parser = RecordingParser()

    result = parser.parse(
        "Cats chase", tokenize=False, relations=True, lemmata=False
    )

    assert str(result) == "Cats/NN/B-NP/O/SBJ chase/NN/B-NP/O/SBJ"
    assert result.tags == [
        "word",
        "part-of-speech",
        "chunk",
        "preposition",
        "relation",
    ]
    assert parser.calls == [
        (
            "labels",
            [
                ["Cats", "NN", "B-NP", "O"],
                ["chase", "NN", "B-NP", "O"],
            ],
        )
    ]


def test_lemmata_true_invokes_lemmatizer_without_labeler():
    parser = RecordingParser()

    result = parser.parse(
        "Cats chase", tokenize=False, relations=False, lemmata=True
    )

    assert str(result) == "Cats/NN/B-NP/O/cats chase/NN/B-NP/O/chase"
    assert result.tags == [
        "word",
        "part-of-speech",
        "chunk",
        "preposition",
        "lemma",
    ]
    assert parser.calls == [
        (
            "lemmata",
            [
                ["Cats", "NN", "B-NP", "O"],
                ["chase", "NN", "B-NP", "O"],
            ],
        )
    ]