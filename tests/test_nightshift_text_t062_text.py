from textblob._text import IRONY, Sentiment


def make_sentiment(*words):
    sentiment = Sentiment()
    for word, pos, polarity, subjectivity, intensity in words:
        dict.__setitem__(
            sentiment,
            word,
            {pos: (polarity, subjectivity, intensity)},
        )
    return sentiment


def test_known_negation_sets_state_for_next_assessment():
    sentiment = make_sentiment(
        ("not", None, 0.0, 0.0, 1.0),
        ("good", None, 0.8, 0.6, 1.0),
    )

    assert sentiment.assessments([("not", None), ("good", None)]) == [
        (["not"], 0.0, 0.0, None),
        (["not", "good"], -0.4, 0.6, None),
    ]


def test_negation_false_leaves_known_negation_as_an_assessment():
    sentiment = make_sentiment(
        ("not", None, 0.0, 0.0, 1.0),
        ("good", None, 0.8, 0.6, 1.0),
    )

    assert sentiment.assessments(
        [("not", None), ("good", None)], negation=False
    ) == [
        (["not"], 0.0, 0.0, None),
        (["good"], 0.8, 0.6, None),
    ]


def test_unknown_negation_with_modifier_uses_special_append_branch():
    sentiment = make_sentiment(
        ("really", "RB", 0.0, 0.5, 1.0),
        ("good", None, 0.8, 0.6, 1.0),
    )

    assert sentiment.assessments(
        [("really", "RB"), ("not", None), ("good", None)]
    ) == [
        (["really", "not", "good"], -0.4, 0.6, None),
    ]


def test_negation_false_skips_unknown_negation_modifier_branch():
    sentiment = make_sentiment(
        ("really", "RB", 0.0, 0.5, 1.0),
        ("good", None, 0.8, 0.6, 1.0),
    )

    assert sentiment.assessments(
        [("really", "RB"), ("not", None), ("good", None)], negation=False
    ) == [
        (["really"], 0.0, 0.5, None),
        (["good"], 0.8, 0.6, None),
    ]


def test_parenthesized_exclamation_creates_standalone_irony_assessment():
    sentiment = make_sentiment(("good", None, 0.8, 0.6, 1.0))

    assert sentiment.assessments([("good", None), ("(!)", None)]) == [
        (["good"], 0.8, 0.6, None),
        (["(!)"], 0.0, 1.0, IRONY),
    ]