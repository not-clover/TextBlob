from textblob._text import ADJECTIVE, ADVERB, Sentiment


def test_assessments_defaults_to_empty_list_when_words_is_none():
    sentiment = Sentiment()

    assert sentiment.assessments() == []
    assert sentiment.assessments(words=None) == []


def test_assessments_ignores_none_separators():
    sentiment = Sentiment()
    sentiment.annotate(
        "good", ADJECTIVE, polarity=0.5, subjectivity=0.4, intensity=1.0
    )

    words = [(None, None), ("good", ADJECTIVE), (None, None)]

    assert sentiment.assessments(words) == [(["good"], 0.5, 0.4, None)]


def test_assessments_applies_modifier_intensity_with_clamping_and_label_replacement():
    sentiment = Sentiment()
    sentiment.annotate(
        "really",
        ADVERB,
        polarity=0.1,
        subjectivity=0.1,
        intensity=2.0,
        label="intensifier",
    )
    sentiment.annotate(
        "good",
        ADJECTIVE,
        polarity=0.8,
        subjectivity=0.7,
        intensity=1.0,
        label="positive",
    )

    result = sentiment.assessments([("really", ADVERB), ("good", ADJECTIVE)])

    # 0.8 * 2.0 and 0.7 * 2.0 both clamp to 1.0; "good" replaces the
    # modifier's label on the combined assessment.
    assert result == [(["really", "good"], 1.0, 1.0, "positive")]


def test_assessments_prepends_negation_and_inverts_known_word_intensity():
    sentiment = Sentiment()
    sentiment.annotate(
        "really",
        ADVERB,
        polarity=0.2,
        subjectivity=0.3,
        intensity=4.0,
        label="intensifier",
    )
    sentiment.annotate(
        "good",
        ADJECTIVE,
        polarity=0.5,
        subjectivity=0.4,
        intensity=1.0,
        label="positive",
    )

    result = sentiment.assessments(
        [("not", None), ("really", ADVERB), ("good", ADJECTIVE)]
    )

    # "not" is prepended to the known modifier, whose intensity 4.0 is
    # inverted to 0.25 and whose n is set to -1. The following known word is
    # therefore scaled by 0.25, and the final polarity is negated and halved.
    assert result == [(["not", "really", "good"], -0.0625, 0.1, "positive")]


def test_assessments_marks_negated_known_word_with_negative_n():
    sentiment = Sentiment()
    sentiment.annotate(
        "good",
        ADJECTIVE,
        polarity=0.8,
        subjectivity=0.6,
        intensity=2.0,
        label="positive",
    )

    result = sentiment.assessments([("not", None), ("good", ADJECTIVE)])

    # n=-1 makes the final polarity -0.5 * 0.8 = -0.4, while subjectivity is
    # unchanged.
    assert result == [(["not", "good"], -0.4, 0.6, "positive")]