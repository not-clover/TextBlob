from textblob._text import Entities


def test_entities_defaults():
    entities = Entities()

    assert entities.path == ""
    assert entities.tag == "NNP"
    assert entities.cmd == ("pers", "loc", "org")
    assert entities.lexicon == {}
    assert dict(entities) == {}


def test_load_lowercases_entities_and_indexes_by_first_word(tmp_path):
    entity_path = tmp_path / "entities.txt"
    entity_path.write_text(
        "Alexander the Great PERS\n"
        "Google ORG\n"
        "New York LOC\n"
        "New Zealand LOC\n",
        encoding="utf-8",
    )
    entities = Entities(path=str(entity_path))

    assert entities.path == str(entity_path)
    entities.load()
    assert dict(entities) == {
        "alexander": [["alexander", "the", "great", "pers"]],
        "google": [["google", "org"]],
        "new": [
            ["new", "york", "loc"],
            ["new", "zealand", "loc"],
        ],
    }


def test_apply_tags_http_urls_with_configured_tag():
    entities = Entities(tag="WEB")
    tokens = [["http://example.com/path", "NN"]]

    assert entities.apply(tokens) == [["http://example.com/path", "WEB"]]


def test_apply_tags_www_domains_with_configured_tag():
    entities = Entities(tag="WEB")
    tokens = [["www.example.c", "NN"]]

    assert entities.apply(tokens) == [["www.example.c", "WEB"]]


def test_apply_tags_email_addresses_with_configured_tag():
    entities = Entities(tag="CONTACT")
    tokens = [["person@example.com", "NN"]]

    assert entities.apply(tokens) == [["person@example.com", "CONTACT"]]


def test_apply_tags_known_entity_with_entity_type(tmp_path):
    entity_path = tmp_path / "entities.txt"
    entity_path.write_text("Alexander the Great PERS\n", encoding="utf-8")
    entities = Entities(path=str(entity_path))
    tokens = [
        ["Alexander", "NNP"],
        ["the", "DT"],
        ["Great", "NNP"],
        ["sat", "VBD"],
    ]

    result = entities.apply(tokens)

    assert result is tokens
    assert result == [
        ["Alexander", "NNP-PERS"],
        ["the", "NNP-PERS"],
        ["Great", "NNP-PERS"],
        ["sat", "VBD"],
    ]