import textblob._text as text_module
from textblob._text import Parser


def test_parser_without_lexicon_initializes_an_empty_lexicon():
    parser = Parser()

    assert parser.lexicon == {}
    assert parser.default == ("NN", "NNP", "CD")
    assert parser.language is None


def test_parser_with_explicit_empty_lexicon_keeps_that_lexicon():
    lexicon = {}

    parser = Parser(lexicon=lexicon, language="en")

    assert parser.lexicon is lexicon
    assert parser.lexicon == {}
    assert parser.language == "en"


def test_find_prepositions_delegates_to_preposition_tagger():
    parser = Parser()
    tokens = [
        ["The", "DT", "B-NP"],
        ["cat", "NN", "I-NP"],
        ["sat", "VBD", "B-VP"],
        ["on", "IN", "B-PP"],
        ["the", "DT", "B-NP"],
        ["mat", "NN", "I-NP"],
    ]

    result = parser.find_prepositions(tokens, ignored_keyword=True)

    assert result == [
        ["The", "DT", "B-NP", "O"],
        ["cat", "NN", "I-NP", "O"],
        ["sat", "VBD", "B-VP", "O"],
        ["on", "IN", "B-PP", "B-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
        ["mat", "NN", "I-NP", "I-PNP"],
    ]


def test_find_labels_delegates_to_module_find_relations(monkeypatch):
    parser = Parser()
    tokens = [["cat", "NN", "I-NP", "O"]]
    expected = [["cat", "NN", "I-NP", "O", "OBJ"]]
    calls = []

    def fake_find_relations(received_tokens):
        calls.append(received_tokens)
        return expected

    monkeypatch.setattr(text_module, "find_relations", fake_find_relations, raising=False)

    result = parser.find_labels(tokens, ignored_keyword=True)

    assert result is expected
    assert calls == [tokens]
    assert calls[0] is tokens


def test_find_lemmata_appends_lowercase_lemmata_without_mutating_tokens():
    parser = Parser()
    tokens = [["Cats", "NNS"], ["ARE", "VBP"], ["running", "VBG"]]

    result = parser.find_lemmata(tokens, ignored_keyword=True)

    assert result == [
        ["Cats", "NNS", "cats"],
        ["ARE", "VBP", "are"],
        ["running", "VBG", "running"],
    ]
    assert tokens == [["Cats", "NNS"], ["ARE", "VBP"], ["running", "VBG"]]
