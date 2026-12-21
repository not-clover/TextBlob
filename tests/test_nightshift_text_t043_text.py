from textblob._text import Entities


def test_apply_advances_through_nonmatches_and_returns_same_token_list():
    entities = Entities()
    entities.append("Ada Lovelace", "pers")
    tokens = [
        ["I", "PRP"],
        ["met", "VBD"],
        ["Ada", "NNP"],
        ["Lovelace", "NNP"],
        ["in", "IN"],
        ["London", "NNP"],
    ]

    result = entities.apply(tokens)

    assert result is tokens
    assert tokens == [
        ["I", "PRP"],
        ["met", "VBD"],
        ["Ada", "NNP-PERS"],
        ["Lovelace", "NNP-PERS"],
        ["in", "IN"],
        ["London", "NNP"],
    ]


def test_append_lowercases_entity_and_uses_pers_by_default():
    entities = Entities()

    entities.append("Arthur Dent")

    assert dict(entities) == {"arthur": [["arthur", "dent", "pers"]]}


def test_extend_appends_multiple_entity_name_pairs():
    entities = Entities()

    entities.extend(
        [
            ("Zaphod Beeblebrox", "pers"),
            ("Sirius Cybernetics Corporation", "org"),
            ("Magrathea", "loc"),
        ]
    )

    assert dict(entities) == {
        "zaphod": [["zaphod", "beeblebrox", "pers"]],
        "sirius": [["sirius", "cybernetics", "corporation", "org"]],
        "magrathea": [["magrathea", "loc"]],
    }
