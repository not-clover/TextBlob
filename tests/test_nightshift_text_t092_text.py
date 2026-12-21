import pytest

from textblob._text import Spelling


def test_known_none_returns_empty_set():
    spelling = Spelling(path="cat 1\n")

    assert spelling._known(None) == set()


def test_edit2_keeps_only_known_distance_two_candidates():
    spelling = Spelling(path="ab 4\nabxy 2\nzzzz 9\n")

    assert spelling._edit2("abcd") == {"ab", "abxy"}


@pytest.mark.parametrize(
    "value",
    ["!?", " \t"],
    ids=["punctuation", "whitespace"],
)
def test_suggest_special_cases_lazy_load_lexicon(value):
    spelling = Spelling(path="cat 7\n")

    assert dict.__len__(spelling) == 0
    assert spelling.suggest(value) == [(value, 1.0)]
    assert dict.__len__(spelling) == 1
    assert dict.__getitem__(spelling, "cat") == 7
