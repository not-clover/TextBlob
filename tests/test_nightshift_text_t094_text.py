import pytest

from textblob._text import Spelling


def make_spelling(lexicon):
    spelling = Spelling()
    for word, count in lexicon.items():
        dict.__setitem__(spelling, word, count)
    return spelling


def test_edit2_retains_only_known_distance_two_candidates():
    spelling = make_spelling({"axd": 4, "abcde": 2, "zzzzz": 1})

    assert spelling._edit2("abc") == {"axd", "abcde"}


def test_known_none_returns_empty_set():
    spelling = make_spelling({"known": 3})

    assert spelling._known(None) == set()


@pytest.mark.parametrize(
    "token",
    [
        "!?",
        " \t",
    ],
)
def test_suggest_loads_lexicon_before_identity_result(tmp_path, token):
    path = tmp_path / "spelling.txt"
    path.write_text("known 3\nwords 1\n", encoding="utf-8")
    spelling = Spelling(path=str(path))
    assert dict.__len__(spelling) == 0

    assert spelling.suggest(token) == [(token, 1.0)]
    assert dict.__len__(spelling) == 2
    assert spelling["known"] == 3


def test_suggest_loads_empty_lexicon_before_identity_result(tmp_path):
    path = tmp_path / "spelling.txt"
    path.write_text("", encoding="utf-8")
    spelling = Spelling(path=str(path))
    assert dict.__len__(spelling) == 0

    assert spelling.suggest("!?") == [("!?", 1.0)]
    assert dict.__len__(spelling) == 0
