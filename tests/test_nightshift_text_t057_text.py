from textblob._text import ADJECTIVE, Score, Sentiment


class ControlledSentiment(Sentiment):
    """A sentiment analyzer with a fixed lexicon and observable branch inputs."""

    def __init__(self):
        super().__init__()
        self.assessments_inputs = []
        self.synset_calls = []
        self.annotate("good", "JJ", polarity=0.5, subjectivity=0.25)
        self.annotate("excellent", "JJ", polarity=1.0, subjectivity=1.0)
        self.annotate("bad", "JJ", polarity=-0.5, subjectivity=0.75)

    def assessments(self, words=None, negation=True):
        words = [] if words is None else list(words)
        self.assessments_inputs.append((words, negation))
        return super().assessments(words, negation)

    def synset(self, id, pos=ADJECTIVE):
        self.synset_calls.append((id, pos))
        return (-0.25, 0.75)


class GlossSynset:
    def __init__(self, synonyms, id, pos, gloss="a synset gloss"):
        self.synonyms = synonyms
        self.id = id
        self.pos = pos
        self.gloss = gloss


class SynsetIdString(str):
    def __new__(cls, value, synonyms, id, pos):
        instance = super().__new__(cls, value)
        instance.synonyms = synonyms
        instance.id = id
        instance.pos = pos
        return instance


class PatternWord:
    def __init__(self, lemma, string, pos):
        self.lemma = lemma
        self.string = string
        self.pos = pos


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


def test_gloss_object_builds_assessment_from_synset():
    sentiment = ControlledSentiment()
    synset = GlossSynset(
        synonyms=("horrible", "awful"), id="a-00193480", pos="a"
    )

    result = sentiment(synset)

    assert isinstance(result, Score)
    assert result == (-0.25, 0.75)
    assert result.assessments == [("horrible", -0.25, 0.75, None)]
    assert sentiment.synset_calls == [("a-00193480", "a")]
    assert sentiment.assessments_inputs == []


def test_synset_id_string_subclass_builds_assessment_from_synset():
    sentiment = ControlledSentiment()
    synset_id = SynsetIdString(
        "a-00193481", synonyms=("dreadful", "terrible"), id="a-00193481", pos="a"
    )

    result = sentiment(synset_id)

    assert isinstance(result, Score)
    assert result == (-0.25, 0.75)
    assert result.assessments == [("dreadful", -0.25, 0.75, None)]
    assert sentiment.synset_calls == [("a-00193481", "a")]
    assert sentiment.assessments_inputs == []


def test_text_like_sentences_build_assessments_input():
    sentiment = ControlledSentiment()
    text = TextLike(
        sentences=[
            [PatternWord(lemma="good", string="good", pos="JJ")],
            [PatternWord(lemma="excellent", string="excellent", pos="JJ")],
        ]
    )

    result = sentiment(text)

    assert sentiment.assessments_inputs == [
        ([("good", "JJ"), ("excellent", "JJ")], True)
    ]
    assert result == (0.75, 0.625)
    assert result.assessments == [
        (["good"], 0.5, 0.25, None),
        (["excellent"], 1.0, 1.0, None),
    ]


def test_sentence_like_lemmata_build_assessments_input():
    sentiment = ControlledSentiment()
    sentence = SentenceLike(
        words=[
            PatternWord(lemma="good", string="good", pos="JJ"),
            PatternWord(lemma="", string="Awful", pos="JJR"),
        ]
    )
    sentiment.annotate("awful", "JJ", polarity=-0.5, subjectivity=0.75)

    result = sentiment(sentence)

    assert sentiment.assessments_inputs == [
        ([("good", "JJ"), ("awful", "JJ")], True)
    ]
    assert result == (0.0, 0.5)
    assert result.assessments == [
        (["good"], 0.5, 0.25, None),
        (["awful"], -0.5, 0.75, None),
    ]


def test_word_like_lemma_builds_assessments_input():
    sentiment = ControlledSentiment()
    word = WordLike(lemma="good", string="ignored", pos="JJR")

    result = sentiment(word, negation=False)

    assert sentiment.assessments_inputs == [([("good", "JJ")], False)]
    assert result == (0.5, 0.25)
    assert result.assessments == [(["good"], 0.5, 0.25, None)]


def test_word_like_empty_lemma_falls_back_to_lowercase_string():
    sentiment = ControlledSentiment()
    word = WordLike(lemma="", string="ExCeLlEnT", pos="JJ")

    result = sentiment(word)

    assert sentiment.assessments_inputs == [([("excellent", "JJ")], True)]
    assert result == (1.0, 1.0)
    assert result.assessments == [(["excellent"], 1.0, 1.0, None)]