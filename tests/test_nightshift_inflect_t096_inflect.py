from textblob.en.inflect import pluralize


def test_custom_plural_takes_precedence_over_builtin_irregular_plural():
    assert pluralize("person") == "people"
    assert pluralize("person", custom={"person": "persons"}) == "persons"
