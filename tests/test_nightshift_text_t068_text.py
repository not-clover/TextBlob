"""Tests for unknown-word handling in :func:`textblob._text.find_tags`."""

from textblob._text import Morphology, find_tags


class RecordingModel:
    """Small model double that records the calls made by ``find_tags``."""

    def __init__(self, unknown=()):
        self.unknown = unknown
        self.calls = []

    def apply(self, token, previous, next):
        self.calls.append((list(token), list(previous), list(next)))
        return [token[0], "MODEL"]


class UnexpectedRuleSet:
    def apply(self, *args):
        raise AssertionError("rules must not be applied when a model is supplied")


def test_model_apply_takes_precedence_over_other_unknown_word_rules():
    model = RecordingModel()

    result = find_tags(
        ["Alice", "42", "running"],
        lexicon=None,
        model=model,
        morphology=UnexpectedRuleSet(),
        context=UnexpectedRuleSet(),
    )

    assert result == [
        ["Alice", "MODEL"],
        ["42", "MODEL"],
        ["running", "MODEL"],
    ]
    assert model.calls == [
        (["Alice", None], [None, None], ["42", None]),
        (["42", None], ["Alice", "MODEL"], ["running", None]),
        (["running", None], ["42", "MODEL"], [None, None]),
    ]


def test_capitalized_non_german_unknown_words_receive_nnp():
    assert find_tags(["Alice"], lexicon=None, language="en") == [["Alice", "NNP"]]
    assert find_tags(["Claire"], lexicon=None, language="fr") == [["Claire", "NNP"]]


def test_german_capitalized_unknown_words_fall_back_to_nn():
    assert find_tags(["Berlin", "München"], lexicon=None, language="de") == [
        ["Berlin", "NN"],
        ["München", "NN"],
    ]


def test_custom_morphology_handles_remaining_unknown_words():
    morphology = Morphology(path="zorch hassuf 2 CUSTOM x")

    result = find_tags(
        ["Alice", "42", "myzorch"],
        lexicon=None,
        morphology=morphology,
        language="en",
    )

    assert result == [
        ["Alice", "NNP"],
        ["42", "CD"],
        ["myzorch", "CUSTOM"],
    ]


def test_non_english_unknown_words_fall_back_to_nn():
    assert find_tags(["bonjour", "chat"], lexicon=None, language="fr") == [
        ["bonjour", "NN"],
        ["chat", "NN"],
    ]


def test_model_unknown_forces_model_for_a_word_known_to_the_lexicon():
    model = RecordingModel(unknown={"known"})

    result = find_tags(
        ["known", "other"],
        lexicon={"known": "JJ", "other": "NN"},
        model=model,
    )

    assert result == [["known", "MODEL"], ["other", "NN"]]
    assert model.calls == [(["known", None], [None, None], ["other", "NN"])]


def test_model_unknown_can_be_used_when_lexicon_is_none():
    model = RecordingModel(unknown={"Alice"})

    assert find_tags(["Alice"], lexicon=None, model=model) == [["Alice", "MODEL"]]
    assert model.calls == [(["Alice", None], [None, None], [None, None])]