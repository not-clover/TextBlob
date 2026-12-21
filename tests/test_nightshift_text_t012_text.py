import pytest

from textblob._text import penntreebank2universal


@pytest.mark.parametrize(
    ("token", "tag", "expected"),
    [
        ("Jean-Luc", "NNP-PERS", ("Jean-Luc", "NN-PERS")),
        ("Alice", "NNPS-PERS", ("Alice", "NN-PERS")),
        ("Paris", "NNP-LOC", ("Paris", "NN-LOC")),
        ("UNICEF", "NNPS-ORG", ("UNICEF", "NN-ORG")),
    ],
)
def test_proper_noun_suffix_tags(token, tag, expected):
    assert penntreebank2universal(token, tag) == expected


@pytest.mark.parametrize("tag", ["NN", "NNS", "NNP", "NNPS", "NP"])
def test_noun_tags_map_to_universal_noun(tag):
    token = "Geese"
    assert penntreebank2universal(token, tag) == (token, "NN")


@pytest.mark.parametrize("tag", ["MD", "VB", "VBD", "VBG", "VBN", "VBP", "VBZ"])
def test_verb_tags_map_to_universal_verb(tag):
    token = "running"
    assert penntreebank2universal(token, tag) == (token, "VB")


@pytest.mark.parametrize("tag", ["JJ", "JJR", "JJS"])
def test_adjective_tags_map_to_universal_adjective(tag):
    token = "better"
    assert penntreebank2universal(token, tag) == (token, "JJ")


@pytest.mark.parametrize("tag", ["RB", "RBR", "RBS", "WRB"])
def test_adverb_tags_map_to_universal_adverb(tag):
    token = "quickly"
    assert penntreebank2universal(token, tag) == (token, "RB")
