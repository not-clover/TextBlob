from textblob.en.inflect import singularize


def test_custom_replacement_precedes_builtin_irregular():
    assert singularize("people", custom={"people": "persons"}) == "persons"
