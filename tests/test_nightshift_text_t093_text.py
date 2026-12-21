import pytest

from textblob._text import Spelling


def _spelling_with_lexicon(entries):
    spelling = Spelling()
    for word, count in entries.items():
        dict.__setitem__(spelling, word, count)
    return spelling


def _write_lexicon(tmp_path):
    path = tmp_path / "tiny-spelling.txt"
    path.write_text("cat 5\ndog 2\n", encoding="utf-8")
    return path


def test_edit2_retains_only_known_distance_two_candidates():
    spelling = _spelling_with_lexicon({"abc": 4, "abd": 2, "dog": 10})

    assert spelling._edit2("a") == {"abc", "abd"}


def test_known_none_returns_empty_set():
    spelling = _spelling_with_lexicon({"cat": 5})

    assert spelling._known(None) == set()
    assert spelling._known(["cat", "missing"]) == {"cat"}


@pytest.mark.parametrize("punctuation", ["!?", "()", "."])
def test_suggest_lazy_loads_before_punctuation_shortcut(tmp_path, punctuation):
    spelling = Spelling(path=str(_write_lexicon(tmp_path)))
    assert dict.__len__(spelling) == 0

    assert spelling.suggest(punctuation) == [(punctuation, 1.0)]
    assert dict.__len__(spelling) == 2
    assert dict.__getitem__(spelling, "cat") == 5
    assert dict.__getitem__(spelling, "dog") == 2


@pytest.mark.parametrize("whitespace", [" \t", "\n", " "])
def test_suggest_lazy_loads_before_whitespace_shortcut(tmp_path, whitespace):
    spelling = Spelling(path=str(_write_lexicon(tmp_path)))
    assert dict.__len__(spelling) == 0

    assert spelling.suggest(whitespace) == [(whitespace, 1.0)]
    assert dict.__len__(spelling) == 2
    assert dict.__getitem__(spelling, "cat") == 5
    assert dict.__getitem__(spelling, "dog") == 2