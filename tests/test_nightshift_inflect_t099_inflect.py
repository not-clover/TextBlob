import pytest

from textblob.en.inflect import pluralize


@pytest.mark.parametrize(
    ("singular", "plural"),
    [
        ("Postmaster General", "Postmasters General"),
        ("mother-in-law", "mothers-in-law"),
        ("school bus", "school buses"),
        ("Major General", "Major Generals"),
    ],
)
def test_pluralize_compound_words(singular, plural):
    assert pluralize(singular) == plural
