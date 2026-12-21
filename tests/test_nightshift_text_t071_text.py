from textblob._text import Morphology, find_tags


class RecordingModel:
    def __init__(self, unknown=()):
        self.unknown = unknown
        self.calls = []

    def apply(self, token, previous, next):
        self.calls.append((token, previous, next))
        return [token[0], "MODEL"]


def make_morphology():
    morphology = Morphology()
    morphology.append("CUSTOM", "-zz")
    return morphology


def test_model_apply_takes_precedence_over_other_unknown_word_strategies():
    model = RecordingModel()
    morphology = make_morphology()

    assert find_tags(
        ["jazz"],
        lexicon=None,
        model=model,
        morphology=morphology,
        language="fr",
    ) == [["jazz", "MODEL"]]
    assert model.calls == [(["jazz", None], (None, None), (None, None))]


def test_model_unknown_reapplies_model_to_known_lexicon_word():
    model = RecordingModel(unknown={"known"})

    assert find_tags(["known"], lexicon={"known": "JJ"}, model=model) == [
        ["known", "MODEL"]
    ]
    assert model.calls == [(["known", None], (None, None), (None, None))]


def test_known_lexicon_word_not_in_model_unknown_keeps_its_tag():
    model = RecordingModel()

    assert find_tags(["known"], lexicon={"known": "JJ"}, model=model) == [
        ["known", "JJ"]
    ]
    assert model.calls == []


def test_capitalized_non_german_unknown_word_gets_nnp():
    assert find_tags(["Alice"], lexicon=None, language="fr") == [["Alice", "NNP"]]


def test_custom_morphology_handles_other_unknown_words():
    assert find_tags(
        ["jazz"], lexicon=None, morphology=make_morphology(), language="en"
    ) == [["jazz", "CUSTOM"]]


def test_german_capitalized_unknown_word_falls_back_to_nn():
    assert find_tags(["Hallo"], lexicon=None, language="de") == [["Hallo", "NN"]]


def test_non_english_unknown_word_falls_back_to_nn():
    assert find_tags(["bonjour"], lexicon=None, language="fr") == [["bonjour", "NN"]]