import pytest

from textblob._text import ADJECTIVE, ADVERB, NOUN, VERB, Sentiment


def make_sentiment(**synsets):
    sentiment = Sentiment()
    sentiment._synsets.update(synsets)
    return sentiment


@pytest.mark.parametrize(
    ("raw_id", "padded_id"),
    [(7, "00000007"), ("42", "00000042"), (193480, "00193480")],
)
@pytest.mark.parametrize(
    ("pos", "prefix"),
    [(NOUN, "n"), (VERB, "v"), (ADJECTIVE, "a"), (ADVERB, "r")],
)
def test_synset_zero_pads_numeric_id_and_adds_pos_prefix(
    raw_id, padded_id, pos, prefix
):
    sentiment = make_sentiment(**{f"{prefix}-{padded_id}": (0.25, 0.75, 1.5)})

    assert sentiment.synset(raw_id, pos=pos) == (0.25, 0.75)


@pytest.mark.parametrize("prefix", ["n", "v", "a", "r"])
def test_synset_preserves_existing_recognized_prefix(prefix):
    synset_id = f"{prefix}-00001234"
    sentiment = make_sentiment(**{synset_id: (0.5, 0.25, 1.0)})

    assert sentiment.synset(synset_id, pos=ADJECTIVE) == (0.5, 0.25)


def test_synset_with_unsupported_pos_leaves_padded_id_bare():
    sentiment = make_sentiment(**{"00000042": (-0.5, 0.8, 1.25)})

    assert sentiment.synset(42, pos="XX") == (-0.5, 0.8)


def test_synset_returns_zero_scores_for_unknown_id():
    sentiment = make_sentiment()

    assert sentiment.synset(999999, pos=NOUN) == (0.0, 0.0)