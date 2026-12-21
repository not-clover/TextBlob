from textblob import TextBlob
from textblob.en import sentiment
from textblob.sentiments import PatternAnalyzer


def test_sentiment_call_applies_negation_by_default():
    result = sentiment("not good")

    assert result == (-0.35, 0.6000000000000001)
    assert result.assessments == [
        (["not", "good"], -0.35, 0.6000000000000001, None)
    ]


def test_sentiment_call_can_disable_negation_explicitly():
    result = sentiment("not good", negation=False)

    assert result == (0.7, 0.6000000000000001)
    assert result.assessments == [
        (["good"], 0.7, 0.6000000000000001, None)
    ]


def test_pattern_analyzer_uses_negation_by_default():
    analyzer = PatternAnalyzer()
    assert analyzer.analyze("not good") == (-0.35, 0.6000000000000001)


def test_textblob_sentiment_uses_negation_by_default():
    blob = TextBlob("not good")
    assert blob.sentiment == (-0.35, 0.6000000000000001)