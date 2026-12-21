"""Tests for the English parser's delegation and tagset mapping."""

import textblob.en as en
from textblob._text import PENN, UNIVERSAL, penntreebank2universal


def _capture_base_find_tags(monkeypatch):
    calls = []

    def fake_find_tags(parser, tokens, **kwargs):
        calls.append((parser, tokens, kwargs))
        return [["base", "result"]]

    monkeypatch.setattr(en._Parser, "find_tags", fake_find_tags)
    return calls


def test_parser_find_lemmata_delegates_to_module_helper(monkeypatch):
    tokens = [["cats", "NNS"], ["sat", "VBD"]]
    lemmata = [["cats", "NNS", "cat"], ["sat", "VBD", "sit"]]
    calls = []

    def fake_find_lemmata(received_tokens):
        calls.append(received_tokens)
        return lemmata

    monkeypatch.setattr(en, "find_lemmata", fake_find_lemmata)
    parser = en.Parser()

    assert parser.find_lemmata(tokens) == lemmata
    assert len(calls) == 1
    assert calls[0] is tokens


def test_parser_find_tags_supplies_universal_mapping(monkeypatch):
    calls = _capture_base_find_tags(monkeypatch)
    # The en module references this converter without importing it.
    monkeypatch.setattr(
        en, "penntreebank2universal", penntreebank2universal, raising=False
    )
    tokens = [["cats", "NNS"], ["ran", "VBD"]]
    parser = en.Parser()

    assert parser.find_tags(tokens, tagset=UNIVERSAL) == [["base", "result"]]

    assert len(calls) == 1
    base_parser, received_tokens, kwargs = calls[0]
    assert base_parser is parser
    assert received_tokens is tokens
    assert kwargs["tagset"] == UNIVERSAL
    mapping = kwargs["map"]
    assert mapping("cats", "NNS") == ("cats", "NN")
    assert mapping("ran", "VBD") == ("ran", "VB")
    assert mapping("happier", "JJR") == ("happier", "JJ")
    assert mapping("?", ".") == ("?", ".")


def test_parser_find_tags_uses_identity_mapping_for_penn(monkeypatch):
    calls = _capture_base_find_tags(monkeypatch)
    tokens = [["cats", "NNS"], ["ran", "VBD"]]
    parser = en.Parser()

    assert parser.find_tags(tokens, tagset=PENN) == [["base", "result"]]

    assert len(calls) == 1
    base_parser, received_tokens, kwargs = calls[0]
    assert base_parser is parser
    assert received_tokens is tokens
    assert kwargs["tagset"] == PENN
    mapping = kwargs["map"]
    assert mapping("cats", "NNS") == ("cats", "NNS")
    assert mapping("ran", "VBD") == ("ran", "VBD")
    assert mapping("?", ".") == ("?", ".")


def test_parser_find_tags_uses_identity_mapping_when_tagset_omitted(monkeypatch):
    calls = _capture_base_find_tags(monkeypatch)
    tokens = [["cats", "NNS"], ["ran", "VBD"]]
    parser = en.Parser()

    assert parser.find_tags(tokens) == [["base", "result"]]

    assert len(calls) == 1
    base_parser, received_tokens, kwargs = calls[0]
    assert base_parser is parser
    assert received_tokens is tokens
    assert "tagset" not in kwargs
    mapping = kwargs["map"]
    assert mapping("cats", "NNS") == ("cats", "NNS")
    assert mapping("ran", "VBD") == ("ran", "VBD")
    assert mapping("?", ".") == ("?", ".")