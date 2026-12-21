from textblob._text import Sentiment


def test_known_negation_is_applied_to_next_assessment():
    analyzer = Sentiment()
    analyzer.annotate("not", "JJ", polarity=-0.2, subjectivity=0.2)
    analyzer.annotate("good", "JJ", polarity=0.8, subjectivity=0.5)

    assert analyzer.assessments([("not", "JJ"), ("good", "JJ")]) == [
        (["not"], -0.2, 0.2, None),
        (["not", "good"], -0.4, 0.5, None),
    ]


def test_known_negation_is_ignored_when_negation_is_false():
    analyzer = Sentiment()
    analyzer.annotate("not", "JJ", polarity=-0.2, subjectivity=0.2)
    analyzer.annotate("good", "JJ", polarity=0.8, subjectivity=0.5)

    assert analyzer.assessments(
        [("not", "JJ"), ("good", "JJ")], negation=False
    ) == [
        (["not"], -0.2, 0.2, None),
        (["good"], 0.8, 0.5, None),
    ]


def test_unknown_negation_with_modifier_uses_special_append_branch():
    analyzer = Sentiment()
    analyzer.annotate("really", "RB", polarity=0.4, subjectivity=0.6)

    assert analyzer.assessments([("really", "RB"), ("not", None)]) == [
        (["really", "not"], -0.2, 0.6, None)
    ]


def test_unknown_negation_with_modifier_is_ignored_when_negation_is_false():
    analyzer = Sentiment()
    analyzer.annotate("really", "RB", polarity=0.4, subjectivity=0.6)

    assert analyzer.assessments(
        [("really", "RB"), ("not", None)], negation=False
    ) == [(["really"], 0.4, 0.6, None)]


def test_parenthesized_exclamation_creates_standalone_irony_assessment():
    analyzer = Sentiment()

    assert analyzer.assessments([("(!)", None)]) == [
        (["(!)"], 0.0, 1.0, "irony")
    ]