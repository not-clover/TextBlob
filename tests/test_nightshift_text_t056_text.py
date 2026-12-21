"""Tests for Sentiment.__call__ input dispatch in textblob._text.

The dispatch in ``Sentiment.__call__`` accepts several pattern-like object
shapes (Synset, Text, Sentence/Chunk, Word).  These tests use a controlled
Sentiment subclass to verify the exact ``(word, pos)`` pairs handed to
``assessments`` for each supported shape.
"""

import pytest

from textblob._text import ADJECTIVE, NOUN, Sentiment


class ControlledSentiment(Sentiment):
    """Sentiment with a fixed lexicon that records assessments() input."""

    def __init__(self, lexicon=None, synsets=None, **kwargs):
        super().__init__(**kwargs)
        self._test_lexicon = lexicon or {}
        self._test_synsets = synsets or {}
        self.assessments_inputs = []

    def load(self, path=None):
        dict.update(self, self._test_lexicon)
        dict.update(self._synsets, self._test_synsets)

    def assessments(self, words=None, negation=True):
        words = list(words) if words is not None else []
        self.assessments_inputs.append((words, negation))
        return super().assessments(words, negation)


class SynsetLike:
    def __init__(self, gloss, synonyms, id, pos):
        self.gloss = gloss
        self.synonyms = synonyms
        self.id = id
        self.pos = pos


class SynsetId(str):
    """A synset-id string carrying the attributes pattern.en.Synset has."""

    def __new__(cls, value, synonyms, id, pos):
        obj = super().__new__(cls, value)
        obj.synonyms = synonyms
        obj.id = id
        obj.pos = pos
        return obj


class TextLike:
    def __init__(self, sentences):
        self.sentences = sentences

    def __iter__(self):
        return iter(self.sentences)


class SentenceLike:
    def __init__(self, words):
        self.words = words
        self.lemmata = [word.lemma for word in words]


class WordLike:
    def __init__(self, lemma, string, pos):
        self.lemma = lemma
        self.string = string
        self.pos = pos


LEXICON = {
    "good": {"JJ": (0.8, 0.6, 1.0)},
    "bad": {"JJ": (-0.5, 0.7, 1.0)},
    "great": {"JJ": (1.0, 1.0, 1.0)},
}

SYNSETS = {
    "a-00193480": (-0.6, 0.9),
    "n-00193480": (0.25, 0.5),
    "a-00000001": (-0.6, 0.9),
}


def test_synset_with_gloss_builds_assessments_from_synonyms_and_synset():
    sentiment = ControlledSentiment(synsets=SYNSETS)
    synset = SynsetLike(
        gloss="a horrible example",
        synonyms=["horrible", "terrible"],
        id=193480,
        pos=NOUN,
    )

    score = sentiment(synset)

    assert score.assessments == [("horrible", 0.25, 0.5, None)]
    assert tuple(score) == (0.25, 0.5)
    # This branch builds the assessments directly; it does not call assessments().
    assert sentiment.assessments_inputs == []


def test_synset_id_string_subclass_builds_assessments_from_synonyms_and_synset():
    sentiment = ControlledSentiment(synsets=SYNSETS)
    synset_id = SynsetId(
        "a-00193480",
        synonyms=["horrible", "terrible"],
        id=1,
        pos=ADJECTIVE,
    )

    score = sentiment(synset_id)

    assert score.assessments == [("horrible", -0.6, 0.9, None)]
    assert tuple(score) == (-0.6, 0.9)
    assert sentiment.assessments_inputs == []


def test_text_with_sentences_builds_assessments_input_from_all_words():
    sentiment = ControlledSentiment(lexicon=LEXICON)
    text = TextLike(
        sentences=[
            [WordLike("good", "Good", "JJR"), WordLike("bad", "bad", "JJ")],
            [WordLike("", "GREAT", "JJ")],
        ]
    )

    score = sentiment(text, negation=False)

    assert sentiment.assessments_inputs == [
        ([("good", "JJ"), ("bad", "JJ"), ("great", "JJ")], False)
    ]
    assert score.assessments == [
        (["good"], 0.8, 0.6, None),
        (["bad"], -0.5, 0.7, None),
        (["great"], 1.0, 1.0, None),
    ]
    assert score[0] == pytest.approx((0.8 - 0.5 + 1.0) / 3)
    assert score[1] == pytest.approx((0.6 + 0.7 + 1.0) / 3)


def test_sentence_or_chunk_with_lemmata_builds_assessments_input_from_words():
    sentiment = ControlledSentiment(lexicon=LEXICON)
    sentence = SentenceLike(
        words=[
            WordLike("bad", "bad", "JJ"),
            WordLike("", "GOOD", "JJR"),
        ]
    )

    score = sentiment(sentence)

    # pos[:2] truncates "JJR" to "JJ"; an empty lemma falls back to string.lower().
    assert sentiment.assessments_inputs == [
        ([("bad", "JJ"), ("good", "JJ")], True)
    ]
    assert score.assessments == [
        (["bad"], -0.5, 0.7, None),
        (["good"], 0.8, 0.6, None),
    ]
    assert score[0] == pytest.approx((-0.5 + 0.8) / 2)
    assert score[1] == pytest.approx((0.7 + 0.6) / 2)


def test_word_with_lemma_builds_single_assessments_input():
    sentiment = ControlledSentiment(lexicon=LEXICON)
    word = WordLike("great", "Great", "JJR")

    score = sentiment(word)

    assert sentiment.assessments_inputs == [([("great", "JJ")], True)]
    assert score.assessments == [(["great"], 1.0, 1.0, None)]
    assert tuple(score) == (1.0, 1.0)


def test_word_with_empty_lemma_uses_lowercase_string_for_assessments_input():
    sentiment = ControlledSentiment(lexicon=LEXICON)
    word = WordLike("", "GOOD", "JJ")

    score = sentiment(word)

    assert sentiment.assessments_inputs == [([("good", "JJ")], True)]
    assert score.assessments == [(["good"], 0.8, 0.6, None)]
    assert tuple(score) == (0.8, 0.6)