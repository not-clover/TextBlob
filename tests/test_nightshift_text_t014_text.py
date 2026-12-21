import pytest

from textblob._text import INTJ, PRT, PUNC, X, penntreebank2universal


def test_penntreebank2universal_uh_returns_interjection():
    assert penntreebank2universal("wow", "UH") == ("wow", INTJ)


@pytest.mark.parametrize("tag", ["POS", "RP", "TO"])
def test_penntreebank2universal_particle_tags(tag):
    assert penntreebank2universal("word", tag) == ("word", PRT)


@pytest.mark.parametrize(
    "tag",
    ["SYM", "LS", ".", "!", "?", ",", ":", "(", ")", '"', "#", "$"],
)
def test_penntreebank2universal_punctuation_tags(tag):
    assert penntreebank2universal(tag, tag) == (tag, PUNC)


def test_penntreebank2universal_unrecognized_lowercase_tag_returns_x():
    assert penntreebank2universal("mystery", "uh") == ("mystery", X)
