from textblob._text import Sentiment
from textblob.en import sentiment as pattern_sentiment
from textblob.sentiments import PatternAnalyzer


def test_known_negation_primes_the_next_assessment():
    sentiment = Sentiment(negations=("no",))
    sentiment.annotate("no", "NN", polarity=0.0, subjectivity=1.0, intensity=1.0)
    sentiment.annotate("good", "JJ", polarity=0.8, subjectivity=0.5, intensity=1.0)

    assert sentiment.assessments([("no", "NN"), ("good", "JJ")]) == [
        (["no"], 0.0, 1.0, None),
        (["no", "good"], -0.4, 0.5, None),
    ]


def test_known_negation_is_ignored_when_negation_is_disabled():
    sentiment = Sentiment(negations=("no",))
    sentiment.annotate("no", "NN", polarity=0.0, subjectivity=1.0, intensity=1.0)
    sentiment.annotate("good", "JJ", polarity=0.8, subjectivity=0.5, intensity=1.0)

    assert sentiment.assessments(
        [("no", "NN"), ("good", "JJ")], negation=False
    ) == [
        (["no"], 0.0, 1.0, None),
        (["good"], 0.8, 0.5, None),
    ]


def test_unknown_negation_after_a_modifier_uses_the_append_branch():
    analyzer = PatternAnalyzer()

    result = analyzer.analyze("really not good", keep_assessments=True)

    assert result.assessments == [
        (["really", "not", "good"], -0.35, 0.6000000000000001, None),
    ]


def test_unknown_negation_after_a_modifier_with_negation_disabled():
    result = pattern_sentiment("really not good", negation=False)

    assert result.assessments == [
        (["really"], 0.2, 0.2, None),
        (["good"], 0.7, 0.6000000000000001, None),
    ]


def test_sarcasm_marker_creates_a_standalone_irony_assessment():
    analyzer = PatternAnalyzer()

    result = analyzer.analyze("good (!)", keep_assessments=True)

    assert result.assessments == [
        (["good"], 0.7, 0.6000000000000001, None),
        (["(!)"], 0.0, 1.0, "irony"),
    ]