import textblob._text as text_module
from textblob._text import Parser


def test_parser_receives_empty_lexicon():
    lexicon = {}
    parser = Parser(lexicon=lexicon)

    assert parser.lexicon is lexicon
    assert parser.default == ("NN", "NNP", "CD")
    assert parser.language is None


def test_empty_lexicon_falls_back_to_default_tags():
    parser = Parser(lexicon={})

    assert parser.find_tags(["unseen", "42"]) == [
        ["unseen", "NN"],
        ["42", "CD"],
    ]


def test_find_prepositions_delegates_to_module_function(monkeypatch):
    parser = Parser(lexicon={})
    tokens = [["on", "IN", "B-PP"]]
    delegated_result = [["on", "IN", "B-PP", "O"]]
    calls = []

    def fake_find_prepositions(tokens_arg):
        calls.append(tokens_arg)
        return delegated_result

    monkeypatch.setattr(
        text_module, "find_prepositions", fake_find_prepositions
    )

    assert parser.find_prepositions(tokens) is delegated_result
    assert calls == [tokens]


def test_find_prepositions_marks_prepositional_noun_phrases():
    parser = Parser(lexicon={})
    tokens = [["on", "IN", "B-PP"], ["the", "DT", "B-NP"]]

    assert parser.find_prepositions(tokens) == [
        ["on", "IN", "B-PP", "B-PNP"],
        ["the", "DT", "B-NP", "I-PNP"],
    ]


def test_find_labels_delegates_to_module_level_find_relations(monkeypatch):
    parser = Parser(lexicon={})
    tokens = [["The", "DT", "B-NP"]]
    delegated_result = [["The", "DT", "B-NP", "NP-SBJ-1"]]
    calls = []

    def fake_find_relations(tokens_arg):
        calls.append(tokens_arg)
        return delegated_result

    monkeypatch.setattr(
        text_module, "find_relations", fake_find_relations, raising=False
    )

    assert parser.find_labels(tokens) is delegated_result
    assert calls == [tokens]


def test_find_lemmata_appends_lowercase_word():
    parser = Parser(lexicon={})
    tokens = [["Cats", "NNS"], ["RUNNING", "VBG"], ["The", "DT"]]

    assert parser.find_lemmata(tokens) == [
        ["Cats", "NNS", "cats"],
        ["RUNNING", "VBG", "running"],
        ["The", "DT", "the"],
    ]
    assert tokens == [["Cats", "NNS"], ["RUNNING", "VBG"], ["The", "DT"]]