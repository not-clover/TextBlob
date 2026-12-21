"""Tests for Sentiment metadata and missing-file loading."""

from textblob._text import Sentiment


def test_sentiment_path_and_initial_metadata():
    path = "missing-sentiment.xml"

    sentiment = Sentiment(path=path)

    assert sentiment.path == path
    assert sentiment.language is None
    assert sentiment.confidence is None


def test_load_missing_configured_path_leaves_state_unchanged(tmp_path):
    missing_path = tmp_path / "missing-sentiment.xml"
    sentiment = Sentiment(path=str(missing_path))

    assert not missing_path.exists()
    assert sentiment.load() is None
    assert dict(sentiment) == {}
    assert sentiment.path == str(missing_path)
    assert sentiment.language is None
    assert sentiment.confidence is None


def test_load_explicit_missing_path_preserves_existing_state(tmp_path):
    configured_path = tmp_path / "configured-sentiment.xml"
    missing_path = tmp_path / "missing-sentiment.xml"
    sentiment = Sentiment(path=str(configured_path), synset="wordnet_id")
    words = {"great": {"JJ": [(1.0, 0.8, 1.0)]}}

    # Bypass lazy loading so the test starts with known, non-empty state.
    dict.__setitem__(sentiment, "great", words["great"])
    sentiment._language = "en"
    sentiment._confidence = 0.5
    sentiment.labeler["damn"] = "profanity"
    sentiment._synsets["a-01123879"] = [(1.0, 0.8, 1.0)]

    assert not missing_path.exists()
    assert sentiment.load(str(missing_path)) is None
    assert dict(sentiment) == words
    assert sentiment.path == str(configured_path)
    assert sentiment.language == "en"
    assert sentiment.confidence == 0.5
    assert sentiment.labeler == {"damn": "profanity"}
    assert sentiment._synsets == {"a-01123879": [(1.0, 0.8, 1.0)]}
    assert sentiment._synset == "wordnet_id"