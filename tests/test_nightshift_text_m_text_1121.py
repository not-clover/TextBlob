import pytest

from textblob.en import sentiment as pattern_sentiment
from textblob.sentiments import PatternAnalyzer


@pytest.fixture
def analyzer():
    return PatternAnalyzer()


def test_assessments_emoticon_smile_exact_score():
    result = pattern_sentiment([":)"])

    assert result.assessments == [([":)"], 0.5, 1.0, "mood")]
    assert result[0] == 0.5
    assert result[1] == 1.0


def test_assessments_emoticon_frown_exact_score():
    result = pattern_sentiment([":("])

    assert result.assessments == [([":("], -0.75, 1.0, "mood")]
    assert result[0] == -0.75
    assert result[1] == 1.0


def test_assessments_negation_halves_and_flips_polarity():
    result = pattern_sentiment(["not", "good"])

    assert result.assessments == [(["not", "good"], -0.35, 0.6000000000000001, None)]
    assert result[0] == -0.35
    assert result[1] == 0.6000000000000001


def test_analyze_string_negation_exact_score(analyzer):
    result = analyzer.analyze("not good", keep_assessments=True)

    assert result.assessments == [(["not", "good"], -0.35, 0.6000000000000001, None)]
    assert result.polarity == -0.35
    assert result.subjectivity == 0.6000000000000001


def test_analyze_string_emoticon_exact_score(analyzer):
    result = analyzer.analyze("Faces have values =)", keep_assessments=True)

    assert result.assessments[-1] == (["=)"], 0.5, 1.0, "mood")