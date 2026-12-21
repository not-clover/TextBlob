import pytest

from textblob.blob import _penn_to_wordnet


@pytest.mark.parametrize(
    ("tag", "expected"),
    [
        ("NN", "n"),
        ("NNS", "n"),
        ("NNP", "n"),
        ("NNPS", "n"),
        ("JJ", "a"),
        ("JJR", "a"),
        ("JJS", "a"),
        ("RB", "r"),
        ("RBR", "r"),
        ("RBS", "r"),
    ],
)
def test_penn_to_wordnet_returns_wordnet_tag(tag, expected):
    assert _penn_to_wordnet(tag) == expected


@pytest.mark.parametrize("tag", ["DT", "IN", "PRP", "CC", "", "nn", None])
def test_penn_to_wordnet_returns_none_for_unsupported_tags(tag):
    assert _penn_to_wordnet(tag) is None
