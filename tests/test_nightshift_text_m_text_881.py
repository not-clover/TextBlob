"""Regression tests for the confidence-threshold comparison in
``textblob._text.Sentiment.load`` (src/textblob/_text.py, line 915).

The threshold check is ``self._confidence <= float(w.attrib.get("confidence", 0.0))``:
words whose confidence equals the threshold must be loaded, and words below it
must be skipped.  Replacing ``<=`` with ``>`` inverts that boundary, so these
tests pin the exact loaded lexicon on both sides of it.
"""

import pytest

from textblob._text import Sentiment


SENTIMENT_XML = """\
<?xml version="1.0" encoding="UTF-8"?>
<sentiment language="en">
<word form="boundary" wordnet_id="a-00000001" pos="JJ" polarity="0.5" subjectivity="0.6" intensity="1.2" confidence="0.9" />
<word form="below" wordnet_id="a-00000002" pos="JJ" polarity="-0.4" subjectivity="0.3" intensity="1.0" confidence="0.8" />
<word form="above" wordnet_id="a-00000003" pos="JJ" polarity="0.7" subjectivity="0.9" intensity="1.0" confidence="0.95" />
<word form="noconf" wordnet_id="a-00000004" pos="JJ" polarity="0.1" subjectivity="0.2" intensity="1.0" />
</sentiment>
"""


@pytest.fixture
def sentiment_path(tmp_path):
    path = tmp_path / "sentiment.xml"
    path.write_text(SENTIMENT_XML, encoding="utf-8")
    return str(path)


def load_sentiment(path, confidence):
    sentiment = Sentiment(path=path, synset="wordnet_id")
    # Sentiment.__init__ leaves _confidence as None; set the threshold directly
    # so load()'s filtering branch (line 915) is exercised.
    sentiment._confidence = confidence
    sentiment.load()
    return sentiment


def test_word_at_confidence_threshold_is_loaded(sentiment_path):
    """confidence == threshold must be accepted (the ``<=`` boundary)."""
    sentiment = load_sentiment(sentiment_path, confidence=0.9)

    assert sentiment["boundary"] == {
        "JJ": [0.5, 0.6, 1.2],
        None: [0.5, 0.6, 1.2],
    }
    assert sentiment._synsets["a-00000001"] == [0.5, 0.6, 1.2]


def test_word_below_confidence_threshold_is_skipped(sentiment_path):
    """confidence < threshold must be rejected, including when the
    attribute is absent (default 0.0)."""
    sentiment = load_sentiment(sentiment_path, confidence=0.9)

    assert "below" not in sentiment
    assert "a-00000002" not in sentiment._synsets
    assert "noconf" not in sentiment
    assert "a-00000004" not in sentiment._synsets


def test_word_above_confidence_threshold_is_loaded(sentiment_path):
    sentiment = load_sentiment(sentiment_path, confidence=0.9)

    assert sentiment["above"] == {
        "JJ": [0.7, 0.9, 1.0],
        None: [0.7, 0.9, 1.0],
    }
    assert sentiment._synsets["a-00000003"] == [0.7, 0.9, 1.0]


def test_zero_confidence_threshold_accepts_missing_confidence(sentiment_path):
    """A missing confidence attribute defaults to 0.0, so a 0.0 threshold
    must accept it (the ``<=`` boundary at zero)."""
    sentiment = load_sentiment(sentiment_path, confidence=0.0)

    assert sentiment["noconf"] == {
        "JJ": [0.1, 0.2, 1.0],
        None: [0.1, 0.2, 1.0],
    }
    assert sentiment._synsets["a-00000004"] == [0.1, 0.2, 1.0]


def test_no_confidence_threshold_loads_every_word(sentiment_path):
    sentiment = load_sentiment(sentiment_path, confidence=None)

    assert sentiment.language == "en"
    assert dict(sentiment) == {
        "boundary": {"JJ": [0.5, 0.6, 1.2], None: [0.5, 0.6, 1.2]},
        "below": {"JJ": [-0.4, 0.3, 1.0], None: [-0.4, 0.3, 1.0]},
        "above": {"JJ": [0.7, 0.9, 1.0], None: [0.7, 0.9, 1.0]},
        "noconf": {"JJ": [0.1, 0.2, 1.0], None: [0.1, 0.2, 1.0]},
    }
    assert sentiment._synsets == {
        "a-00000001": [0.5, 0.6, 1.2],
        "a-00000002": [-0.4, 0.3, 1.0],
        "a-00000003": [0.7, 0.9, 1.0],
        "a-00000004": [0.1, 0.2, 1.0],
    }