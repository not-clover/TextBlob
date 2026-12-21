from textblob.en.inflect import pluralize


def test_pluralize_genitive_with_plural_owner_ending_in_s():
    assert pluralize("dog's") == "dogs'"


def test_pluralize_genitive_with_plural_owner_not_ending_in_s():
    assert pluralize("child's") == "children's"


def test_pluralize_genitive_with_trailing_apostrophe():
    assert pluralize("dogs'") == "dogs'"
