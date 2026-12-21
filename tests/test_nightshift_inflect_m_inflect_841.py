from textblob.en.inflect import singularize


def test_singularize_hyphenated_compound_with_in_preposition():
    # Line 859: "-" in word -> compound recursion branch.
    assert singularize("mothers-in-law") == "mother-in-law"


def test_singularize_hyphenated_compound_with_at_preposition():
    # words[1] == "at" is in plural_prepositions, so the first part is
    # singularized and the remainder is kept intact.
    assert singularize("attorneys-at-law") == "attorney-at-law"


def test_singularize_hyphenated_compound_passes_custom_mapping():
    # The custom mapping is forwarded to the recursive singularize call.
    custom = {"geese": "goose"}
    assert singularize("geese-in-law", custom=custom) == "goose-in-law"