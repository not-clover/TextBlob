from textblob._text import Sentiment


def test_path_language_and_confidence_defaults():
    sentiment = Sentiment()

    assert sentiment.path == ""
    assert sentiment.language is None
    assert sentiment.confidence is None
    assert dict(sentiment) == {}


def test_path_property_exposes_constructor_path(tmp_path):
    missing_path = str(tmp_path / "does-not-exist.xml")

    sentiment = Sentiment(path=missing_path)

    assert sentiment.path == missing_path
    assert sentiment.language is None
    assert sentiment.confidence is None


def test_load_without_path_does_not_change_empty_dictionary_or_metadata(tmp_path):
    missing_path = str(tmp_path / "does-not-exist.xml")
    sentiment = Sentiment(path=missing_path)

    result = sentiment.load()

    assert result is None
    assert dict(sentiment) == {}
    assert sentiment.labeler == {}
    assert sentiment.path == missing_path
    assert sentiment.language is None
    assert sentiment.confidence is None


def test_load_explicit_missing_path_preserves_existing_dictionary_and_metadata(tmp_path):
    missing_path = str(tmp_path / "still-does-not-exist.xml")
    sentiment = Sentiment(path=str(tmp_path / "original.xml"), synset="wordnet_id")
    dict.__setitem__(sentiment, "great", {"JJ": [1.0, 0.5, 1.0]})

    result = sentiment.load(missing_path)

    assert result is None
    assert dict(sentiment) == {"great": {"JJ": [1.0, 0.5, 1.0]}}
    assert sentiment.labeler == {}
    assert sentiment.path == str(tmp_path / "original.xml")
    assert sentiment.language is None
    assert sentiment.confidence is None
    assert sentiment._synset == "wordnet_id"
    assert sentiment._synsets == {}