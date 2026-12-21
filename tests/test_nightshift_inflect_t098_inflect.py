import pytest

from textblob.en.inflect import pluralize


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        # First-word replacement for a compound title.
        ("Postmaster General", "Postmasters General"),
        # First-word replacement when the second word is a preposition.
        ("mother-in-law", "mothers-in-law"),
        # Default final-word replacement for other compounds.
        ("school bus", "school buses"),
        # Category guard: Major is in general-generals, so the final word
        # takes the default path instead of the first-word path.
        ("Major General", "Major Generals"),
    ],
)
def test_pluralize_compound_words(word, expected):
    assert pluralize(word) == expected