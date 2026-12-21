import textblob._text as text_module
from textblob._text import Parser


def test_parser_defaults_to_empty_lexicon():
    parser = Parser()

    assert parser.lexicon == {}
    assert parser.default == ("NN", "NNP", "CD")
    assert parser.language is None


def test_parser_accepts_explicit_empty_lexicon():
    lexicon = {}

    parser = Parser(lexicon=lexicon)

    assert parser.lexicon is lexicon


def test_find_prepositions_returns_annotated_tokens():
    parser = Parser()
    tokens = [
        ["sat", "VBD", "B-VP"],
        ["on", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["mat", "NN", "I-NP"],
    ]

    assert parser.find_prepositions(tokens) == [
        ["sat", "VBD", "B-VP", "O"],
        ["on", "IN", "B-PP", "B-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["mat", "NN", "I-NP", "I-PNP"],
    ]


def test_find_prepositions_delegates_to_module_function(monkeypatch):
    parser = Parser()
    tokens = [["on", "IN", "B-PP"]]
    delegated_result = [["on", "IN", "B-PP", "B-PNP"]]
    calls = []

    def fake_find_prepositions(received_tokens):
        calls.append(received_tokens)
        return delegated_result

    monkeypatch.setattr(
        text_module, "find_prepositions", fake_find_prepositions
    )

    assert parser.find_prepositions(tokens) is delegated_result
    assert calls == [tokens]


def test_find_labels_delegates_to_module_find_relations(monkeypatch):
    parser = Parser()
    tokens = [["The", "DT", "B-NP"], ["cat", "NN", "I-NP"]]
    labeled_tokens = [
        ["The", "DT", "B-NP", "NP-SBJ-1"],
        ["cat", "NN", "I-NP", "NP-SBJ-1"],
    ]
    calls = []

    def fake_find_relations(received_tokens):
        calls.append(received_tokens)
        return labeled_tokens

    monkeypatch.setattr(
        text_module, "find_relations", fake_find_relations, raising=False
    )

    assert parser.find_labels(tokens) is labeled_tokens
    assert calls == [tokens]


def test_find_lemmata_appends_lowercase_lemma():
    parser = Parser()
    tokens = [
        ["Cats", "NNS", "B-NP"],
        ["Are", "VBP", "B-VP"],
        ["RUNNING", "VBG", "I-VP"],
    ]

    assert parser.find_lemmata(tokens) == [
        ["Cats", "NNS", "B-NP", "cats"],
        ["Are", "VBP", "B-VP", "are"],
        ["RUNNING", "VBG", "I-VP", "running"],
    ]
    assert tokens == [
        ["Cats", "NNS", "B-NP"],
        ["Are", "VBP", "B-VP"],
        ["RUNNING", "VBG", "I-VP"],
    ]