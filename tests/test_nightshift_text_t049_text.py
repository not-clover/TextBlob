"""Tests for Sentiment path/language/confidence and loading behavior."""

from textblob._text import Sentiment

SENTIMENT_XML = """<?xml version="1.0" encoding="UTF-8"?>
<sentiment language="en">
    <word form="great" wordnet_id="a-00000001" pos="JJ" polarity="1.0"
          subjectivity="1.0" intensity="1.0" confidence="1.0"
          label="positive" />
    <word form="terrible" wordnet_id="a-00000002" pos="JJ" polarity="-1.0"
          subjectivity="1.0" intensity="1.0" confidence="0.0" />
</sentiment>
"""


def write_sentiment_xml(tmp_path):
    path = tmp_path / "sentiment.xml"
    path.write_text(SENTIMENT_XML, encoding="utf-8")
    return path


def test_path_defaults_to_empty_string():
    sentiment = Sentiment()

    assert sentiment.path == ""


def test_path_returns_configured_path():
    sentiment = Sentiment(path="custom-sentiment.xml")

    assert sentiment.path == "custom-sentiment.xml"


def test_language_is_none_initially():
    sentiment = Sentiment()

    assert sentiment.language is None


def test_confidence_is_none_initially():
    sentiment = Sentiment()

    assert sentiment.confidence is None


def test_successful_load_updates_getters_and_dictionary(tmp_path):
    path = write_sentiment_xml(tmp_path)
    sentiment = Sentiment(path=str(path), synset="wordnet_id")

    assert sentiment.load() is None

    assert sentiment.path == str(path)
    assert sentiment.language == "en"
    assert sentiment.confidence is None
    assert dict.keys(sentiment) == {"great", "terrible"}
    assert dict.__getitem__(sentiment, "great") == {
        "JJ": [1.0, 1.0, 1.0],
        None: [1.0, 1.0, 1.0],
    }
    assert dict.__getitem__(sentiment, "terrible") == {
        "JJ": [-1.0, 1.0, 1.0],
        None: [-1.0, 1.0, 1.0],
    }
    assert sentiment.labeler == {"great": "positive"}
    assert sentiment._synsets == {
        "a-00000001": [1.0, 1.0, 1.0],
        "a-00000002": [-1.0, 1.0, 1.0],
    }


def test_confidence_getter_returns_non_none_value_and_filters_load(tmp_path):
    path = write_sentiment_xml(tmp_path)
    sentiment = Sentiment(path=str(path), synset="wordnet_id")
    sentiment._confidence = 0.5

    assert sentiment.confidence == 0.5
    assert sentiment.load() is None

    assert sentiment.path == str(path)
    assert sentiment.language == "en"
    assert sentiment.confidence == 0.5
    assert dict.keys(sentiment) == {"great"}
    assert dict.__getitem__(sentiment, "great")[None] == [1.0, 1.0, 1.0]
    assert sentiment.labeler == {"great": "positive"}
    assert sentiment._synsets == {"a-00000001": [1.0, 1.0, 1.0]}


def test_load_nonexistent_default_path_leaves_state_unchanged():
    sentiment = Sentiment(path="missing-sentiment.xml")
    metadata_before = sentiment.__dict__.copy()

    assert sentiment.load() is None

    assert sentiment.path == "missing-sentiment.xml"
    assert sentiment.language is None
    assert sentiment.confidence is None
    assert dict.__len__(sentiment) == 0
    assert sentiment._synsets == {}
    assert sentiment.labeler == {}
    assert sentiment.__dict__ == metadata_before


def test_load_nonexistent_explicit_path_leaves_state_unchanged():
    sentiment = Sentiment(path="missing-default-sentiment.xml")
    metadata_before = sentiment.__dict__.copy()

    assert sentiment.load("another-missing-sentiment.xml") is None

    assert sentiment.path == "missing-default-sentiment.xml"
    assert sentiment.language is None
    assert sentiment.confidence is None
    assert dict.__len__(sentiment) == 0
    assert sentiment._synsets == {}
    assert sentiment.labeler == {}
    assert sentiment.__dict__ == metadata_before
