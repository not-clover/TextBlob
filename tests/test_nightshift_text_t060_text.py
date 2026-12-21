from textblob._text import Sentiment


def test_assessments_with_no_words_and_only_none_separators():
    sentiment = Sentiment()

    assert sentiment.assessments() == []
    assert sentiment.assessments(words=None) == []
    assert sentiment.assessments([(None, None)]) == []


def test_assessments_known_word_after_modifier_clamps_scores_and_replaces_label():
    sentiment = Sentiment()
    sentiment.annotate(
        "really",
        "RB",
        polarity=0.2,
        subjectivity=0.4,
        intensity=2.0,
        label="modifier",
    )
    sentiment.annotate(
        "good",
        "JJ",
        polarity=0.75,
        subjectivity=0.5,
        intensity=1.0,
        label="positive",
    )

    assessments = sentiment.assessments(
        [(None, None), ("really", "RB"), (None, None), ("good", "JJ"), (None, None)]
    )

    assert assessments == [(["really", "good"], 1.0, 1.0, "positive")]


def test_assessments_negated_known_word_prepends_negation_and_reverses_polarity():
    sentiment = Sentiment()
    sentiment.annotate(
        "good",
        "JJ",
        polarity=0.4,
        subjectivity=0.6,
        intensity=2.0,
        label="positive",
    )

    assessments = sentiment.assessments(
        [("not", None), (None, None), ("good", "JJ")]
    )

    assert assessments == [(["not", "good"], -0.2, 0.6, "positive")]


def test_assessments_negated_modifier_uses_inverted_intensity_for_next_word():
    sentiment = Sentiment()
    sentiment.annotate(
        "good",
        "RB",
        polarity=0.4,
        subjectivity=0.6,
        intensity=2.0,
        label="positive",
    )
    sentiment.annotate(
        "great",
        "JJ",
        polarity=0.5,
        subjectivity=0.8,
        intensity=1.0,
        label="target",
    )

    assessments = sentiment.assessments(
        [("not", None), ("good", "RB"), (None, None), ("great", "JJ")]
    )

    assert assessments == [(["not", "good", "great"], -0.125, 0.4, "target")]