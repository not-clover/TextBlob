import textblob._text as text_module


def test_parser_accepts_empty_lexicon():
    lexicon = {}

    parser = text_module.Parser(lexicon=lexicon)

    assert parser.lexicon is lexicon
    assert parser.lexicon == {}
    assert parser.default == ("NN", "NNP", "CD")
    assert parser.language is None


def test_parser_without_lexicon_uses_empty_dictionary():
    parser = text_module.Parser()

    assert parser.lexicon == {}


def test_find_prepositions_returns_annotated_tokens():
    parser = text_module.Parser(lexicon={})
    tokens = [
        ["The", "DT", "B-NP"],
        ["cat", "NN", "I-NP"],
        ["on", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["mat", "NN", "I-NP"],
    ]

    result = parser.find_prepositions(tokens)

    assert result is tokens
    assert result == [
        ["The", "DT", "B-NP", "O"],
        ["cat", "NN", "I-NP", "O"],
        ["on", "IN", "B-PP", "B-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["mat", "NN", "I-NP", "I-PNP"],
    ]


def test_find_labels_delegates_to_module_find_relations(monkeypatch):
    parser = text_module.Parser(lexicon={})
    tokens = [["Cats", "NNS", "B-NP", "O"]]
    labeled_tokens = [["Cats", "NNS", "B-NP", "O", "NP-SBJ-1"]]
    calls = []

    def fake_find_relations(received_tokens):
        calls.append(received_tokens)
        return labeled_tokens

    monkeypatch.setattr(
        text_module, "find_relations", fake_find_relations, raising=False
    )

    result = parser.find_labels(tokens)

    assert result is labeled_tokens
    assert result == [["Cats", "NNS", "B-NP", "O", "NP-SBJ-1"]]
    assert len(calls) == 1
    assert calls[0] is tokens


def test_find_lemmata_appends_lowercase_lemmata():
    parser = text_module.Parser(lexicon={})
    tokens = [["Cats", "NNS"], ["RUNNING", "VBG"], ["The", "DT"]]

    result = parser.find_lemmata(tokens)

    assert result == [
        ["Cats", "NNS", "cats"],
        ["RUNNING", "VBG", "running"],
        ["The", "DT", "the"],
    ]