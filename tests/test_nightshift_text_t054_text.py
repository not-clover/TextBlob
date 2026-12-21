from textblob._text import Sentiment


class RecordingSentiment(Sentiment):
    """A Sentiment whose collaborators return controlled values."""

    def __init__(self, synset_result=(-0.6, 1.0)):
        super().__init__()
        self.synset_result = synset_result
        self.synset_calls = []
        self.assessment_calls = []
        self.assessment_result = [("controlled", 0.25, 0.5, None)]

    def synset(self, id, pos="JJ"):
        self.synset_calls.append((id, pos))
        return self.synset_result

    def assessments(self, words=None, negation=True):
        if words is None:
            words = []
        self.assessment_calls.append((list(words), negation))
        return list(self.assessment_result)


class GlossObject:
    def __init__(self, gloss, synonyms, id, pos):
        self.gloss = gloss
        self.synonyms = synonyms
        self.id = id
        self.pos = pos


class SynsetString(str):
    pass


class WordLike:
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


def assert_controlled_score(result):
    assert tuple(result) == (0.25, 0.5)
    assert result.assessments == [("controlled", 0.25, 0.5, None)]


def test_object_with_gloss_builds_assessment_from_synset():
    sentiment = RecordingSentiment(synset_result=(-0.75, 0.875))
    glossed = GlossObject(
        gloss="a feeling of great dislike",
        synonyms=("horrible", "awful"),
        id=193480,
        pos="JJ",
    )

    result = sentiment(glossed)

    assert sentiment.synset_calls == [(193480, "JJ")]
    assert sentiment.assessment_calls == []
    assert tuple(result) == (-0.75, 0.875)
    assert result.assessments == [("horrible", -0.75, 0.875, None)]


def test_synset_string_subclass_builds_assessment_from_synset():
    sentiment = RecordingSentiment(synset_result=(0.5, 0.25))
    synset_string = SynsetString("a-00193480")
    synset_string.synonyms = ("terrible", "dreadful")
    synset_string.id = 193480
    synset_string.pos = "JJ"

    result = sentiment(synset_string)

    assert sentiment.synset_calls == [(193480, "JJ")]
    assert sentiment.assessment_calls == []
    assert tuple(result) == (0.5, 0.25)
    assert result.assessments == [("terrible", 0.5, 0.25, None)]


def test_plain_string_builds_lowercased_word_input():
    sentiment = RecordingSentiment()
    sentiment.tokenizer = lambda text: text.split()

    result = sentiment("A Good MOVIE")

    assert sentiment.assessment_calls == [
        ([("a", None), ("good", None), ("movie", None)], True)
    ]
    assert_controlled_score(result)


def test_text_like_flattens_sentences_into_lemma_and_pos_input():
    sentiment = RecordingSentiment()
    text = TextLike(
        sentences=[
            [
                WordLike(lemma="good", string="Good", pos="JJ"),
                WordLike(lemma="", string="BETTER", pos="JJR"),
            ],
            [WordLike(lemma="movie", string="Movie", pos="NN")],
        ]
    )

    result = sentiment(text)

    assert sentiment.assessment_calls == [
        ([("good", "JJ"), ("better", "JJ"), ("movie", "NN")], True)
    ]
    assert_controlled_score(result)


def test_sentence_like_builds_input_from_words_and_lemmata():
    sentiment = RecordingSentiment()
    sentence = SentenceLike(
        words=[
            WordLike(lemma="wonderful", string="wonderful", pos="JJ"),
            WordLike(lemma="", string="ACTING", pos="NN"),
        ]
    )

    result = sentiment(sentence)

    assert sentiment.assessment_calls == [
        ([("wonderful", "JJ"), ("acting", "NN")], True)
    ]
    assert_controlled_score(result)


def test_word_like_uses_lemma_and_truncates_pos():
    sentiment = RecordingSentiment()
    word = WordLike(lemma="better", string="ignored", pos="JJR")

    result = sentiment(word, negation=False)

    assert sentiment.assessment_calls == [([("better", "JJ")], False)]
    assert_controlled_score(result)


def test_word_like_falls_back_to_lowercased_string():
    sentiment = RecordingSentiment()
    word = WordLike(lemma="", string="GREAT", pos="JJ")

    result = sentiment(word)

    assert sentiment.assessment_calls == [([("great", "JJ")], True)]
    assert_controlled_score(result)