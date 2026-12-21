from textblob.en.inflect import singularize


def test_singularize_hyphenated_compound_with_prepositional_second_element():
    assert singularize("mothers-in-law") == "mother-in-law"


def test_singularize_hyphenated_compound_preserves_multi_hyphen_tail():
    assert singularize("mothers-in-law-to-be") == "mother-in-law-to-be"


def test_singularize_hyphenated_word_with_non_prepositional_second_element_falls_through():
    assert singularize("dogs-cats") == "dogs-cat"
