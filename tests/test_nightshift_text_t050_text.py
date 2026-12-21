from textblob._text import Sentiment


def test_sentiment_path_language_and_confidence_defaults():
    sentiment = Sentiment()

    assert sentiment.path == ""
    assert sentiment.language is None
    assert sentiment.confidence is None
    assert dict(sentiment) == {}
    assert sentiment.labeler == {}
    assert sentiment._synsets == {}


def test_load_missing_default_path_leaves_sentiment_unchanged(tmp_path):
    missing = tmp_path / "missing.xml"
    sentiment = Sentiment(path=str(missing))

    result = sentiment.load()

    assert result is None
    assert sentiment.path == str(missing)
    assert sentiment.language is None
    assert sentiment.confidence is None
    assert dict(sentiment) == {}
    assert sentiment.labeler == {}
    assert sentiment._synsets == {}


def test_successful_load_then_missing_reload_preserves_state(tmp_path):
    lexicon = tmp_path / "sentiment.xml"
    lexicon.write_text(
        '<sentiment language="nl">'
        '<word form="goed" wordnet_id="a-00000001" pos="JJ" '
        'polarity="0.8" subjectivity="0.6" intensity="1.2" '
        'confidence="0.9" label="positive" />'
        "</sentiment>",
        encoding="utf-8",
    )
    sentiment = Sentiment(path=str(lexicon), synset="wordnet_id")

    assert sentiment.path == str(lexicon)
    assert sentiment.language is None
    assert sentiment.confidence is None

    assert sentiment.load() is None

    expected_words = {
        "goed": {
            "JJ": [0.8, 0.6, 1.2],
            None: [0.8, 0.6, 1.2],
        }
    }
    assert sentiment.path == str(lexicon)
    assert sentiment.language == "nl"
    assert sentiment.confidence is None
    assert dict(sentiment) == expected_words
    assert sentiment.labeler == {"goed": "positive"}
    assert sentiment._synsets == {"a-00000001": [0.8, 0.6, 1.2]}

    missing = tmp_path / "does-not-exist.xml"
    assert sentiment.load(str(missing)) is None

    assert sentiment.path == str(lexicon)
    assert sentiment.language == "nl"
    assert sentiment.confidence is None
    assert dict(sentiment) == expected_words
    assert sentiment.labeler == {"goed": "positive"}
    assert sentiment._synsets == {"a-00000001": [0.8, 0.6, 1.2]}