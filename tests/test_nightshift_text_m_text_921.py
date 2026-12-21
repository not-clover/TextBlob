from textblob._text import Sentiment


def test_load_only_adds_labels_for_entries_with_both_form_and_label(tmp_path):
    sentiment_path = tmp_path / "sentiment.xml"
    sentiment_path.write_text(
        """<?xml version="1.0" encoding="UTF-8"?>
<sentiment language="en">
    <word form="damn" polarity="-0.5" subjectivity="0.8" label="profanity" />
    <word form="great" polarity="0.5" subjectivity="0.8" />
    <word polarity="0.5" subjectivity="0.8" label="unlabeled-form" />
</sentiment>
""",
        encoding="utf-8",
    )
    sentiment = Sentiment(path=str(sentiment_path))

    sentiment.load()

    assert sentiment.labeler == {"damn": "profanity"}
