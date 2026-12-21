import textblob.en as en
from textblob._text import PENN, UNIVERSAL, penntreebank2universal


def test_find_lemmata_delegates_to_module_level_helper(monkeypatch):
    tokens = [["cats", "NNS"], ["sat", "VBD"]]
    delegated = [["cats", "NNS", "cat"], ["sat", "VBD", "sit"]]
    calls = []

    def fake_find_lemmata(received_tokens):
        calls.append(received_tokens)
        return delegated

    monkeypatch.setattr(en, "find_lemmata", fake_find_lemmata)

    assert en.Parser().find_lemmata(tokens) is delegated
    assert calls == [tokens]


def test_find_tags_universal_supplies_penn_to_universal_mapping(monkeypatch):
    tokens = ["Cats", "chased", "mice"]
    tagged = [["Cats", "NN"], ["chased", "VB"], ["mice", "NN"]]
    calls = []

    def fake_base_find_tags(self, received_tokens, **kwargs):
        calls.append((self, received_tokens, kwargs))
        return tagged

    # The lambda installed by Parser.find_tags resolves this name in textblob.en.
    monkeypatch.setattr(
        en, "penntreebank2universal", penntreebank2universal, raising=False
    )
    monkeypatch.setattr(en._Parser, "find_tags", fake_base_find_tags)

    parser = en.Parser()
    assert parser.find_tags(tokens, tagset=UNIVERSAL) is tagged

    assert len(calls) == 1
    receiver, received_tokens, kwargs = calls[0]
    assert receiver is parser
    assert received_tokens is tokens
    assert kwargs["tagset"] == UNIVERSAL

    mapping = kwargs["map"]
    assert mapping("cats", "NNS") == ("cats", "NN")
    assert mapping("chased", "VBD") == ("chased", "VB")
    assert mapping("better", "JJR") == ("better", "JJ")
    assert mapping("quickly", "RBS") == ("quickly", "RB")
    assert mapping("with", "IN") == ("with", "PP")
    assert mapping("and", "CC") == ("and", "CJ")
    assert mapping("5", "CD") == ("5", "NO")
    assert mapping("wow", "UH") == ("wow", "UH")
    assert mapping(".", ".") == (".", ".")
    assert mapping("unknown", "UNKNOWN") == ("unknown", "X")


def test_find_tags_penn_supplies_identity_mapping(monkeypatch):
    tokens = ["Cats", "sat"]
    tagged = [["Cats", "NNP"], ["sat", "VBD"]]
    calls = []

    def fake_base_find_tags(self, received_tokens, **kwargs):
        calls.append((self, received_tokens, kwargs))
        return tagged

    monkeypatch.setattr(en._Parser, "find_tags", fake_base_find_tags)

    parser = en.Parser()
    assert parser.find_tags(tokens, tagset=PENN) is tagged

    assert len(calls) == 1
    receiver, received_tokens, kwargs = calls[0]
    assert receiver is parser
    assert received_tokens is tokens
    assert kwargs["tagset"] == PENN
    assert kwargs["map"]("Cats", "NNPS") == ("Cats", "NNPS")
    assert kwargs["map"]("sat", "VBD") == ("sat", "VBD")


def test_find_tags_omitted_tagset_supplies_identity_mapping(monkeypatch):
    tokens = ["Cats", "sat"]
    tagged = [["Cats", "NNP"], ["sat", "VBD"]]
    calls = []

    def fake_base_find_tags(self, received_tokens, **kwargs):
        calls.append((self, received_tokens, kwargs))
        return tagged

    monkeypatch.setattr(en._Parser, "find_tags", fake_base_find_tags)

    parser = en.Parser()
    assert parser.find_tags(tokens) is tagged

    assert len(calls) == 1
    receiver, received_tokens, kwargs = calls[0]
    assert receiver is parser
    assert received_tokens is tokens
    assert "tagset" not in kwargs
    assert kwargs["map"]("Cats", "NNPS") == ("Cats", "NNPS")
    assert kwargs["map"]("sat", "VBD") == ("sat", "VBD")