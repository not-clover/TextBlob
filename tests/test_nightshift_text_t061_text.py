from textblob._text import Sentiment


def make_sentiment():
    """A small, fully deterministic Sentiment lexicon.

    Intensities are powers of two so the modifier/negation arithmetic
    (multiplication, clamping, inversion) produces exact floats.
    """
    s = Sentiment()
    s["very"] = {"RB": (0.0, 0.0, 2.0), None: (0.0, 0.0, 2.0)}
    s["really"] = {"RB": (0.0, 0.5, 2.0), None: (0.0, 0.5, 2.0)}
    s["good"] = {"JJ": (0.75, 0.75, 1.0), None: (0.75, 0.75, 1.0)}
    s["bad"] = {"JJ": (-0.75, 0.75, 1.0), None: (-0.75, 0.75, 1.0)}
    s.labeler.update({"very": "intensifier", "good": "positive", "bad": "negative"})
    return s


def test_assessments_defaults_words_none_to_empty_list():
    s = make_sentiment()

    assert s.assessments() == []
    assert s.assessments(None) == []


def test_assessments_skips_none_separators():
    s = make_sentiment()

    result = s.assessments([("good", "JJ"), (None, None)])

    assert result == [(["good"], 0.75, 0.75, "positive")]


def test_assessments_known_word_after_modifier_clamps_and_replaces_label():
    s = make_sentiment()

    result = s.assessments(
        [
            ("very", "RB"),
            (None, None),
            ("good", "JJ"),
            ("very", "RB"),
            ("bad", "JJ"),
        ]
    )

    # p * modifier intensity and s * modifier intensity are clamped to
    # [-1.0, +1.0]; the modifier's label is replaced by the known word's.
    assert result == [
        (["very", "good"], 1.0, 1.0, "positive"),
        (["very", "bad"], -1.0, 1.0, "negative"),
    ]


def test_assessments_negated_known_word_prepends_negation():
    s = make_sentiment()

    result = s.assessments([("not", None), ("good", "JJ")])

    # "not" is prepended and n=-1 flips/halves the polarity.
    assert result == [(["not", "good"], -0.375, 0.75, "positive")]


def test_assessments_negation_inverts_intensity_for_following_modifier():
    s = make_sentiment()

    result = s.assessments([("not", None), ("really", "RB"), ("good", "JJ")])

    # "really" has intensity 2.0; negation inverts it to 1/2.0 = 0.5,
    # which is then used to scale "good": 0.75 * 0.5 = 0.375.
    # n=-1 then flips/halves the polarity: 0.375 * -0.5 = -0.1875.
    assert result == [(["not", "really", "good"], -0.1875, 0.375, "positive")]