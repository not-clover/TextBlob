import pytest

from textblob._text import Spelling


def make_spelling(tmp_path, lexicon):
    path = tmp_path / "spelling.txt"
    path.write_text(lexicon, encoding="utf-8")
    return Spelling(path=str(path))


def test_edit2_retains_only_known_distance_two_candidates(tmp_path):
    spelling = make_spelling(tmp_path, "a 1\nc 1\ndog 1\n")

    assert spelling._edit2("cat") == {"a", "c"}


def test_known_with_none_returns_empty_set(tmp_path):
    spelling = make_spelling(tmp_path, "cat 1\n")

    assert spelling._known(None) == set()


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        (".,;", [(".,;", 1.0)]),
        (" \t", [(" \t", 1.0)]),
    ],
)
def test_suggest_lazy_loads_before_returning_literal(tmp_path, word, expected):
    spelling = make_spelling(tmp_path, "hello 5\nworld 3\n")

    assert spelling.suggest(word) == expected
    assert dict(spelling) == {"hello": 5, "world": 3}