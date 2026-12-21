from textblob._text import Sentiment


def test_annotate_stores_truthy_label_in_labeler():
    sentiment = Sentiment()

    sentiment.annotate(
        "fantastic",
        pos="JJ",
        polarity=0.9,
        subjectivity=0.8,
        intensity=1.2,
        label="praise",
    )

    assert sentiment.labeler == {"fantastic": "praise"}
    assert sentiment["fantastic"] == {
        "JJ": (0.9, 0.8, 1.2),
        None: (0.9, 0.8, 1.2),
    }


def test_annotate_falsy_label_preserves_labeler_and_stores_scores():
    sentiment = Sentiment()
    sentiment.labeler["known"] = "existing"
    original_labeler = sentiment.labeler.copy()

    sentiment.annotate(
        "plain",
        pos="NN",
        polarity=-0.25,
        subjectivity=0.5,
        intensity=0.75,
        label="",
    )

    assert sentiment.labeler == original_labeler
    assert "plain" not in sentiment.labeler
    assert sentiment["plain"] == {
        "NN": (-0.25, 0.5, 0.75),
        None: (-0.25, 0.5, 0.75),
    }