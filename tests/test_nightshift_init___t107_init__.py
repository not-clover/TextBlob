import pytest

import textblob.en as english
from textblob.en.inflect import singularize


@pytest.fixture
def lemma_helpers(monkeypatch):
    """Provide the legacy helpers referenced by textblob.en.find_lemmata."""
    infinitive = object()
    conjugate_calls = []

    def conjugate(word, form):
        conjugate_calls.append((word, form))
        return {"Running": "Run"}.get(word)

    monkeypatch.setattr(english, "singularize", singularize, raising=False)
    monkeypatch.setattr(english, "INFINITIVE", infinitive, raising=False)
    monkeypatch.setattr(english, "conjugate", conjugate, raising=False)
    return infinitive, conjugate_calls


def test_find_lemmata_with_mixed_tags_appends_lowercased_lemmata_in_place(
    lemma_helpers,
):
    infinitive, conjugate_calls = lemma_helpers
    tokens = [
        ["Cats", "NNS"],
        ["Running", "VBG"],
        ["Should", "MD"],
        ["Quickly", "RB"],
    ]

    result = english.find_lemmata(tokens)

    assert result is tokens
    assert result == [
        ["Cats", "NNS", "cat"],
        ["Running", "VBG", "run"],
        ["Should", "MD", "should"],
        ["Quickly", "RB", "quickly"],
    ]
    assert conjugate_calls == [("Running", infinitive), ("Should", infinitive)]


def test_find_lemmata_non_targeted_pos_keeps_lowercased_word_without_helpers():
    tokens = [["Already", "NN"]]

    result = english.find_lemmata(tokens)

    assert result is tokens
    assert result == [["Already", "NN", "already"]]


@pytest.mark.parametrize("conjugated", [None, ""])
def test_find_lemmata_modal_falls_back_to_lowercased_original(
    monkeypatch, conjugated
):
    tokens = [["Could", "MD"]]

    def no_infinitive(word, form):
        return conjugated

    monkeypatch.setattr(english, "INFINITIVE", object(), raising=False)
    monkeypatch.setattr(english, "conjugate", no_infinitive, raising=False)

    result = english.find_lemmata(tokens)

    assert result is tokens
    assert result == [["Could", "MD", "could"]]
