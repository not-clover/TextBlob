import pytest

from textblob.en.inflect import pluralize, singularize


@pytest.mark.parametrize(
    ("plural_possessive", "singular_possessive"),
    [
        ("dogs'", "dog's"),
        ("cats'", "cat's"),
        ("children'", "child's"),
        ("men'", "man's"),
        ("people'", "person's"),
        ("geese'", "goose's"),
        ("feet'", "foot's"),
        ("oxen'", "ox's"),
    ],
)
def test_singularize_trailing_apostrophe(plural_possessive, singular_possessive):
    assert singularize(plural_possessive) == singular_possessive


def test_singularize_trailing_apostrophe_round_trip_from_pluralize():
    assert singularize(pluralize("dog") + "'") == "dog's"
    assert singularize(pluralize("child") + "'") == "child's"


def test_singularize_trailing_apostrophe_after_singular_noun():
    assert singularize("dog'") == "dog's"


def test_singularize_trailing_apostrophe_case_behavior():
    assert singularize("Dogs'") == "Dog's"
    assert singularize("Children'") == "child's"


def test_singularize_trailing_apostrophe_for_uninflected_and_uncountable():
    assert singularize("sheep'") == "sheep's"
    assert singularize("information'") == "information's"
