from textblob._text import ADJECTIVE, Sentiment


class ControlledSentiment(Sentiment):
    """Sentiment double that records how __call__ builds assessment inputs."""

    def __init__(self, assessment_result=None, synset_score=(0.0, 0.0)):
        super().__init__()
        self.assessment_result = list(assessment_result or [])
        self.synset_score = synset_score
        self.synset_calls = []
        self.assessments_calls = []

    def synset(self, id, pos=ADJECTIVE):
        self.synset_calls.append((id, pos))
        return self.synset_score

    def assessments(self, words=None, negation=True):
        words = [] if words is None else list(words)
        self.assessments_calls.append((words, negation))
        return list(self.assessment_result)


class GlossObject:
    gloss = "a feeling of great unhappiness"
    synonyms = ["horrible", "awful"]
    id = "a-00193480"
    pos = ADJECTIVE


class SynsetString(str):
    """A synset identifier string carrying the attributes of a synset."""

    def __new__(cls, value, synonyms, id, pos):
        obj = str.__new__(cls, value)
        obj.synonyms = synonyms
        obj.id = id
        obj.pos = pos
        return obj


class WordDouble:
    def __init__(self, lemma, string, pos):
        self.lemma = lemma
        self.string = string
        self.pos = pos


class SentenceDouble:
    def __init__(self, words):
        self.words = list(words)
        self.lemmata = [word.lemma for word in self.words]

    def __iter__(self):
        return iter(self.words)


class ChunkDouble(SentenceDouble):
    pass


class TextDouble:
    def __init__(self, sentences):
        self.sentences = list(sentences)

    def __iter__(self):
        return iter(self.sentences)


def test_gloss_object_builds_assessment_from_synset():
    sentiment = ControlledSentiment(synset_score=(-0.625, 0.875))

    result = sentiment(GlossObject())

    assert sentiment.synset_calls == [("a-00193480", ADJECTIVE)]
    assert sentiment.assessments_calls == []
    assert result.assessments == [("horrible", -0.625, 0.875, None)]
    assert result == (-0.625, 0.875)


def test_synset_string_subclass_builds_assessment_from_synset():
    sentiment = ControlledSentiment(synset_score=(-0.9, 1.0))
    synset = SynsetString("c_267", ["verschrikkelijk", "afschuwelijk"], "c_267", "JJ")

    result = sentiment(synset)

    assert isinstance(synset, str)
    assert sentiment.synset_calls == [("c_267", "JJ")]
    assert sentiment.assessments_calls == []
    assert result.assessments == [("verschrikkelijk", -0.9, 1.0, None)]
    assert result == (-0.9, 1.0)


def test_text_like_object_flattens_sentences_into_assessments_input():
    assessment_result = [(["good", "great", "terrible"], 0.25, 0.5, None)]
    sentiment = ControlledSentiment(assessment_result=assessment_result)
    text = TextDouble(
        [
            SentenceDouble(
                [
                    WordDouble("good", "good", "JJ"),
                    WordDouble("", "GREAT", "JJR"),
                ]
            ),
            SentenceDouble([WordDouble("", "terrible", "NN")]),
        ]
    )

    result = sentiment(text, negation=False)

    assert sentiment.assessments_calls == [
        ([("good", "JJ"), ("great", "JJ"), ("terrible", "NN")], False)
    ]
    assert result.assessments == assessment_result
    assert result == (0.25, 0.5)


def test_sentence_like_object_uses_words_for_assessments_input():
    assessment_result = [(["good", "bad"], -0.125, 0.75, "mixed")]
    sentiment = ControlledSentiment(assessment_result=assessment_result)
    sentence = SentenceDouble(
        [
            WordDouble("good", "good", "JJ"),
            WordDouble("", "BAD", "JJR"),
        ]
    )

    result = sentiment(sentence)

    assert sentiment.assessments_calls == [
        ([("good", "JJ"), ("bad", "JJ")], True)
    ]
    assert result.assessments == assessment_result
    assert result == (-0.125, 0.75)


def test_chunk_like_object_uses_words_for_assessments_input():
    assessment_result = [(["nice"], 0.5, 0.5, None)]
    sentiment = ControlledSentiment(assessment_result=assessment_result)
    chunk = ChunkDouble([WordDouble("nice", "nice", "JJ")])

    result = sentiment(chunk)

    assert sentiment.assessments_calls == [([("nice", "JJ")], True)]
    assert result.assessments == assessment_result
    assert result == (0.5, 0.5)


def test_word_like_object_with_lemma_builds_single_assessments_input():
    assessment_result = [(["good"], 0.75, 0.875, None)]
    sentiment = ControlledSentiment(assessment_result=assessment_result)
    word = WordDouble("good", "good", "JJ")

    result = sentiment(word)

    assert sentiment.assessments_calls == [([("good", "JJ")], True)]
    assert result.assessments == assessment_result
    assert result == (0.75, 0.875)


def test_word_like_object_without_lemma_falls_back_to_lowercase_string():
    assessment_result = [(["lovely"], 0.625, 1.0, None)]
    sentiment = ControlledSentiment(assessment_result=assessment_result)
    word = WordDouble("", "LOVELY", "JJR")

    result = sentiment(word)

    assert sentiment.assessments_calls == [([("lovely", "JJ")], True)]
    assert result.assessments == assessment_result
    assert result == (0.625, 1.0)