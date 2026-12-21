from textblob.en.inflect import pluralize


def test_pluralize_genitive_singular_ending_in_s():
    # "dog's" -> "dogs'": recursion strips "'s", pluralizes the owner,
    # then appends "'" because the plural already ends in "s".
    assert pluralize("dog's") == "dogs'"
    assert pluralize("cat's") == "cats'"


def test_pluralize_genitive_plural_not_ending_in_s():
    # "child's" -> "children's": the owner's plural ("children") does not
    # end in "s", so "'s" is appended instead of "'".
    assert pluralize("child's") == "children's"
    assert pluralize("mouse's") == "mice's"


def test_pluralize_word_ending_in_apostrophe_only():
    # Exercises the first disjunct (word.endswith("'")) on its own.
    assert pluralize("dog'") == "dogs'"
    assert pluralize("child'") == "children's"


def test_pluralize_genitive_uses_custom_dictionary():
    # The recursive call must use the custom dictionary for the owner.
    assert pluralize("dog's", custom={"dog": "hounds"}) == "hounds'"
    assert pluralize("child's", custom={"child": "children"}) == "children's"