from textblob._text import Morphology, find_tags


class RecordingModel:
    def __init__(self, unknown=(), tag="MODEL"):
        self.unknown = unknown
        self.tag = tag
        self.calls = []

    def apply(self, token, previous, next):
        self.calls.append((token, previous, next))
        return [token[0], self.tag]


def test_model_apply_takes_precedence_over_capitalized_nnp():
    model = RecordingModel()

    assert find_tags(["Alice"], lexicon=None, model=model) == [["Alice", "MODEL"]]
    assert model.calls == [(["Alice", None], (None, None), (None, None))]


def test_capitalized_non_german_unknown_words_get_nnp():
    assert find_tags(["Alice"], lexicon=None) == [["Alice", "NNP"]]
    assert find_tags(["Camille"], lexicon=None, language="fr") == [
        ["Camille", "NNP"]
    ]


def test_german_capitalized_unknown_words_fall_back_to_nn():
    assert find_tags(["Berlin"], lexicon=None, language="de") == [["Berlin", "NN"]]


def test_custom_morphology_handles_other_unknown_words():
    morphology = Morphology()
    morphology.append("JJ", "qzx")

    assert find_tags(["blorqzx"], lexicon=None, morphology=morphology) == [
        ["blorqzx", "JJ"]
    ]


def test_non_english_unknown_words_fall_back_to_default_nn():
    assert find_tags(["quickly"], lexicon=None, language="fr") == [["quickly", "NN"]]


def test_model_unknown_forces_model_for_lexicon_known_word():
    model = RecordingModel(unknown=["known"])

    result = find_tags(
        ["known", "other", "plain"],
        lexicon={"known": "JJ", "plain": "NN"},
        model=model,
    )

    assert result == [["known", "MODEL"], ["other", "MODEL"], ["plain", "NN"]]
    assert model.calls == [
        (["known", None], (None, None), ["other", None]),
        (["other", None], ["known", "MODEL"], ["plain", "NN"]),
    ]


def test_empty_model_unknown_leaves_known_words_unchanged():
    model = RecordingModel(unknown=[])

    result = find_tags(["known", "blorf"], lexicon={"known": "JJ"}, model=model)

    assert result == [["known", "JJ"], ["blorf", "MODEL"]]
    assert model.calls == [(["blorf", None], ["known", "JJ"], (None, None))]