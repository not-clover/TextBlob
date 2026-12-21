from textblob._text import Score, Sentiment


def make_sentiment():
    sentiment = Sentiment()
    sentiment.annotate("good", None, polarity=0.5, subjectivity=0.25)
    sentiment.annotate("bad", None, polarity=-1.0, subjectivity=1.0)
    sentiment.annotate("very", "RB", polarity=0.2, subjectivity=0.3, intensity=2.0)
    return sentiment


class Document:
    def __init__(self, terms):
        self.terms = terms

    def __iter__(self):
        return iter(self.terms)


def test_document_uses_feature_weights_for_weighted_average():
    sentiment = make_sentiment()
    document = Document({"good": 1.0, "bad": 3.0})

    score = sentiment(document)

    assert isinstance(score, Score)
    assert score == (-0.625, 0.8125)
    assert score.assessments == [
        (["good"], 0.5, 0.25, None),
        (["bad"], -1.0, 1.0, None),
    ]


def test_dict_uses_word_weights_for_weighted_average():
    sentiment = make_sentiment()

    score = sentiment({"good": 1.0, "bad": 3.0})

    assert score == (-0.625, 0.8125)
    assert score.assessments == [
        (["good"], 0.5, 0.25, None),
        (["bad"], -1.0, 1.0, None),
    ]


def test_plain_word_list_uses_unweighted_average():
    sentiment = make_sentiment()

    score = sentiment(["good", "bad"])

    assert score == (-0.25, 0.625)
    assert score.assessments == [
        (["good"], 0.5, 0.25, None),
        (["bad"], -1.0, 1.0, None),
    ]


def test_document_terms_keep_modifier_scan_across_separators():
    sentiment = make_sentiment()
    document = Document({"very": 1.0, "good": 1.0})

    score = sentiment(document)

    assert score == (1.0, 0.5)
    assert score.assessments == [(["very", "good"], 1.0, 0.5, None)]


def test_dict_terms_keep_negation_scan_across_separators():
    sentiment = make_sentiment()

    score = sentiment({"not": 1.0, "good": 1.0})

    assert score == (-0.25, 0.25)
    assert score.assessments == [(["not", "good"], -0.25, 0.25, None)]


def test_unsupported_input_returns_empty_score():
    sentiment = make_sentiment()

    score = sentiment(object())

    assert type(score) is Score
    assert score == (0, 0)
    assert score.assessments == []