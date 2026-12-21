"""Tests for Sentiment's dispatch of supported assessment input types."""

from textblob._text import ADJECTIVE, Score, Sentiment


class RecordingSentiment(Sentiment):
    """Sentiment with controlled synset and assessment results."""

    def __init__(
        self,
        synset_result=(-0.6, 0.9),
        assessment_result=None,
        **kwargs,
    ):
        super().__init__(**kwargs)
        self.synset_result = synset_result
        self.assessment_result = assessment_result or [
            (["recorded"], 0.25, 0.5, "test-label")
        ]
        self.synset_calls = []
        self.assessment_calls = []

    def synset(self, id, pos=ADJECTIVE):
        self.synset_calls.append((id, pos))
        return self.synset_result

    def assessments(self, words=None, negation=True):
        self.assessment_calls.append((list(words or []), negation))
        return list(self.assessment_result)


class GlossObject:
    gloss = "a controlled gloss"
    synonyms = ["horrible", "dreadful"]
    id = 193480
    pos = "JJ"


class SynsetString(str):
    def __new__(cls, value, synonyms, synset_id, pos):
        instance = str.__new__(cls, value)
        instance.synonyms = synonyms
        instance.id = synset_id
        instance.pos = pos
        return instance


class FakeWord:
    def __init__(self, lemma, string, pos):
        self.lemma = lemma
        self.string = string
        self.pos = pos


class LemmaSequence:
    def __init__(self, words):
        self.lemmata = [word.lemma for word in words]
        self.words = words


class FakeSentence(LemmaSequence):
    def __iter__(self):
        return iter(self.words)


class FakeChunk(LemmaSequence):
    pass


class FakeText:
    def __init__(self, sentences):
        self.sentences = sentences

    def __iter__(self):
        return iter(self.sentences)


def assert_controlled_assessment_score(score):
    assert score == Score(0.25, 0.5, [(["recorded"], 0.25, 0.5, "test-label")])
    assert score[0] == 0.25
    assert score[1] == 0.5
    assert score.assessments == [(["recorded"], 0.25, 0.5, "test-label")]


def test_object_with_gloss_builds_assessments_from_synset():
    sentiment = RecordingSentiment()

    score = sentiment(GlossObject())

    assert sentiment.synset_calls == [(193480, "JJ")]
    assert sentiment.assessment_calls == []
    assert isinstance(score, Score)
    assert score == (-0.6, 0.9)
    assert score[0] == -0.6
    assert score[1] == 0.9
    assert score.assessments == [("horrible", -0.6, 0.9, None)]


def test_str_subclass_with_synset_attributes_builds_assessments_from_synset():
    sentiment = RecordingSentiment(synset_result=(-0.9, 1.0))
    synset = SynsetString(
        "a-00193480",
        synonyms=["verschrikkelijk", "horrible"],
        synset_id="a-00193480",
        pos="JJ",
    )

    score = sentiment(synset)

    assert sentiment.synset_calls == [("a-00193480", "JJ")]
    assert sentiment.assessment_calls == []
    assert isinstance(score, Score)
    assert score == (-0.9, 1.0)
    assert score[0] == -0.9
    assert score[1] == 1.0
    assert score.assessments == [("verschrikkelijk", -0.9, 1.0, None)]


def test_text_like_with_sentences_builds_assessments_for_each_sentence_word():
    sentiment = RecordingSentiment()
    text = FakeText(
        [
            FakeSentence(
                [
                    FakeWord("good", "Good", "JJ"),
                    FakeWord("", "MOVIE", "NN"),
                ]
            ),
            FakeSentence([FakeWord("better", "Better", "JJR")]),
        ]
    )

    score = sentiment(text, negation=False)

    assert sentiment.synset_calls == []
    assert sentiment.assessment_calls == [
        (
            [("good", "JJ"), ("movie", "NN"), ("better", "JJ")],
            False,
        )
    ]
    assert_controlled_assessment_score(score)


def test_sentence_like_with_lemmata_builds_assessments_from_words():
    sentiment = RecordingSentiment()
    sentence = FakeSentence(
        [
            FakeWord("wonderful", "Wonderful", "JJ"),
            FakeWord(None, "Things", "NNS"),
        ]
    )

    score = sentiment(sentence)

    assert sentiment.synset_calls == []
    assert sentiment.assessment_calls == [
        ([("wonderful", "JJ"), ("things", "NN")], True)
    ]
    assert_controlled_assessment_score(score)


def test_chunk_like_with_lemmata_builds_assessments_from_words():
    sentiment = RecordingSentiment()
    chunk = FakeChunk([FakeWord("awful", "Awful", "JJR")])

    score = sentiment(chunk)

    assert sentiment.synset_calls == []
    assert sentiment.assessment_calls == [([("awful", "JJ")], True)]
    assert_controlled_assessment_score(score)


def test_word_like_with_lemma_builds_single_word_assessments_input():
    sentiment = RecordingSentiment()
    word = FakeWord("better", "Better", "JJR")

    score = sentiment(word)

    assert sentiment.synset_calls == []
    assert sentiment.assessment_calls == [([("better", "JJ")], True)]
    assert_controlled_assessment_score(score)