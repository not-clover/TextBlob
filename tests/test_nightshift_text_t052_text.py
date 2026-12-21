from textblob._text import ADJECTIVE, ADVERB, NOUN, VERB, Sentiment


class ControlledSentiment(Sentiment):
    """Sentiment with deterministic data and observable lazy loading."""

    def __init__(self, synsets=None):
        super().__init__()
        self.synsets_to_load = dict(synsets or {})
        self.load_count = 0

    def load(self, path=None):
        self.load_count += 1
        dict.__setitem__(self, "loaded", True)
        dict.update(self._synsets, self.synsets_to_load)


def test_empty_synset_lookup_loads_once_then_uses_loaded_data():
    sentiment = ControlledSentiment(
        {"a-00193480": (-0.6, 1.0, 1.0), "a-00000001": (0.25, 0.5, 1.5)}
    )

    assert sentiment.load_count == 0
    assert sentiment.synset(193480) == (-0.6, 1.0)
    assert sentiment.load_count == 1
    assert sentiment.synset("a-00000001") == (0.25, 0.5)
    assert sentiment.load_count == 1


def test_non_empty_synset_lookup_does_not_load():
    sentiment = ControlledSentiment()
    dict.__setitem__(sentiment, "already-loaded", True)
    sentiment._synsets["a-00123456"] = (-0.125, 0.875, 1.0)

    assert sentiment.synset(123456) == (-0.125, 0.875)
    assert sentiment.load_count == 0


def test_unknown_synset_after_loading_returns_zeroes():
    sentiment = ControlledSentiment({"a-00193480": (-0.6, 1.0, 1.0)})

    assert sentiment.synset(99999999) == (0.0, 0.0)
    assert sentiment.load_count == 1


def test_synset_pos_prefixes_and_extra_values_are_used_correctly():
    sentiment = ControlledSentiment()
    dict.__setitem__(sentiment, "already-loaded", True)
    dict.update(
        sentiment._synsets,
        {
            "n-00123456": (0.1, 0.2, 1.0),
            "v-00123456": (0.3, 0.4, 1.0),
            "a-00123456": (0.5, 0.6, 1.0),
            "r-00123456": (0.7, 0.8, 1.0),
        },
    )

    assert sentiment.synset(123456, pos=NOUN) == (0.1, 0.2)
    assert sentiment.synset(123456, pos=VERB) == (0.3, 0.4)
    assert sentiment.synset(123456, pos=ADJECTIVE) == (0.5, 0.6)
    assert sentiment.synset(123456, pos=ADVERB) == (0.7, 0.8)
    assert sentiment.load_count == 0
