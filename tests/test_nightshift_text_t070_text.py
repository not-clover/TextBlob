from textblob._text import Morphology, find_tags


class StubModel:
    def __init__(self, unknown=()):
        self.unknown = unknown

    def apply(self, token, previous, next):
        return [token[0], "MODEL"]


def make_morphology():
    morphology = Morphology()
    morphology.insert(0, "VBG", "-ling")
    return morphology


def test_model_takes_precedence_over_other_unknown_word_rules():
    model = StubModel()

    assert find_tags(
        ["Alice", "123", "duckling"],
        lexicon=None,
        model=model,
        morphology=make_morphology(),
        language="fr",
    ) == [
        ["Alice", "MODEL"],
        ["123", "MODEL"],
        ["duckling", "MODEL"],
    ]


def test_model_also_applies_to_known_tokens_listed_in_model_unknown():
    model = StubModel(unknown={"known"})

    assert find_tags(
        ["known", "other"],
        lexicon={"known": "NN", "other": "JJ"},
        model=model,
    ) == [
        ["known", "MODEL"],
        ["other", "JJ"],
    ]


def test_capitalized_unknown_non_german_word_is_tagged_nnp():
    assert find_tags(["Alice", "alice"], lexicon=None) == [
        ["Alice", "NNP"],
        ["alice", "NN"],
    ]


def test_capitalized_german_unknown_word_falls_back_to_nn():
    assert find_tags(["Berlin"], lexicon=None, language="de") == [
        ["Berlin", "NN"]
    ]


def test_custom_morphology_handles_other_unknown_words():
    assert find_tags(
        ["Alice", "123", "duckling"],
        lexicon=None,
        morphology=make_morphology(),
    ) == [
        ["Alice", "NNP"],
        ["123", "CD"],
        ["duckling", "VBG"],
    ]


def test_non_english_unknown_words_fall_back_to_nn():
    assert find_tags(["chats"], lexicon=None, language="fr") == [["chats", "NN"]]