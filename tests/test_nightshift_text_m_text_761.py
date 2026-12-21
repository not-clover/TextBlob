from textblob._text import Entities


def test_entities_preserves_explicit_lexicon():
    lexicon = {"Google": [["google", "org"]]}

    entities = Entities(lexicon=lexicon, path="entities.txt", tag="NNP-ORG")

    assert entities.lexicon is lexicon
    assert entities.lexicon == {"Google": [["google", "org"]]}
    assert entities.path == "entities.txt"
    assert entities.tag == "NNP-ORG"
    assert entities.cmd == ("pers", "loc", "org")


def test_entities_defaults_to_empty_lexicon():
    entities = Entities()

    assert entities.lexicon == {}
    assert entities.path == ""
    assert entities.tag == "NNP"
    assert entities.cmd == ("pers", "loc", "org")
