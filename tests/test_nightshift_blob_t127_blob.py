from collections import namedtuple

import pytest

from textblob import TextBlob
from textblob.sentiments import BaseSentimentAnalyzer


AssessmentResult = namedtuple(
    "AssessmentResult", ["polarity", "subjectivity", "assessments"]
)


class StubSentimentAnalyzer(BaseSentimentAnalyzer):
    def __init__(self, result):
        super().__init__()
        self.result = result
        self.calls = []

    def analyze(self, text, keep_assessments=False):
        self.calls.append((text, keep_assessments))
        return self.result


@pytest.mark.parametrize(
    "result",
    [
        AssessmentResult(polarity=0.0, subjectivity=0.0, assessments=[]),
        AssessmentResult(
            polarity=0.8,
            subjectivity=0.6,
            assessments=[("great", 0.8, 0.6), ("morning", 0.2, 0.4)],
        ),
    ],
    ids=["empty-assessments", "populated-assessments"],
)
def test_sentiment_assessments_requests_and_returns_analyzer_result(result):
    raw = "  Exact raw text, including punctuation and whitespace!  "
    analyzer = StubSentimentAnalyzer(result)
    blob = TextBlob(raw, analyzer=analyzer)

    actual = blob.sentiment_assessments

    assert actual is result
    assert actual.polarity == result.polarity
    assert actual.subjectivity == result.subjectivity
    assert actual.assessments is result.assessments
    assert actual.assessments == result.assessments
    assert analyzer.calls == [(raw, True)]
