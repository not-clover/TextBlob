from textblob._text import Entities


def test_entities_defaults_and_path():
    entities = Entities()

    assert entities.path == ""
    assert entities.tag == "NNP"
    assert entities.cmd == ("pers", "loc", "org")

    custom = Entities(path="custom-entities.txt", tag="CUSTOM")
    assert custom.path == "custom-entities.txt"
    assert custom.tag == "CUSTOM"


def test_entities_load_lowercases_and_indexes_by_first_word():
    source = "Alexander The Great PERS\nAT&T ORG\nAda Lovelace PERS"
    entities = Entities(path=source)

    assert entities.path == source
    assert entities["alexander"] == [["alexander", "the", "great", "pers"]]
    assert entities["at&t"] == [["at&t", "org"]]
    assert entities["ada"] == [["ada", "lovelace", "pers"]]
    assert "Alexander" not in entities
    assert entities.get("ADA") is None


def test_entities_apply_tags_http_www_and_email_with_configured_tag():
    entities = Entities(tag="WEB")
    tokens = [
        ["http://example.com/path", "NN"],
        ["www.example.c", "NN"],
        ["user@example.com", "NN"],
        ["plain", "NN"],
    ]

    result = entities.apply(tokens)

    assert result is tokens
    assert result == [
        ["http://example.com/path", "WEB"],
        ["www.example.c", "WEB"],
        ["user@example.com", "WEB"],
        ["plain", "NN"],
    ]


def test_entities_apply_tags_known_entity():
    entities = Entities(path="Ada Lovelace PERS")
    tokens = [["Ada", "NN"], ["Lovelace", "NN"]]

    assert entities.apply(tokens) == [
        ["Ada", "NNP-PERS"],
        ["Lovelace", "NNP-PERS"],
    ]
