from textblob._text import Spelling


def test_suggest_returns_unknown_word_with_zero_confidence():
    spelling = Spelling()

    assert spelling.suggest("zzzz") == [("zzzz", 0.0)]
