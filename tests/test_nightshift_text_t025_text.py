from textblob._text import Morphology


def test_morphology_defaults():
    morphology = Morphology()

    assert morphology.path == ""
    assert morphology.lexicon == {}
    assert isinstance(morphology, list)
    assert set(morphology.cmd) == {
        "char",
        "haspref",
        "hassuf",
        "addpref",
        "addsuf",
        "deletepref",
        "deletesuf",
        "goodleft",
        "goodright",
        "fchar",
        "fhaspref",
        "fhassuf",
        "faddpref",
        "faddsuf",
        "fdeletepref",
        "fdeletesuf",
        "fgoodleft",
        "fgoodright",
    }
    assert set(morphology.cmd.values()) == {True}


def test_morphology_path_and_lexicon():
    lexicon = {"quick": "JJ"}

    morphology = Morphology(lexicon=lexicon, path="rules.txt")

    assert morphology.path == "rules.txt"
    assert morphology.lexicon is lexicon


def test_morphology_loads_rules_from_temporary_file(tmp_path):
    rules_path = tmp_path / "morphology.txt"
    rules_path.write_text(
        ";;; morphological rules\n"
        "\n"
        "ly hassuf RB x\n"
        "NN s fhassuf NNS x\n",
        encoding="utf-8",
    )
    morphology = Morphology(path=str(rules_path))

    morphology.load()

    assert list(morphology) == [
        ["ly", "hassuf", "RB", "x"],
        ["NN", "s", "fhassuf", "NNS", "x"],
    ]


def test_apply_updates_and_returns_token_with_untagged_rule():
    morphology = Morphology()
    list.append(morphology, ["ly", "hassuf", "RB", "x"])
    token = ["quickly", "NN"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["quickly", "RB"]
    assert token[1] == "RB"


def test_apply_updates_and_returns_token_with_tagged_rule():
    morphology = Morphology()
    list.append(morphology, ["NN", "s", "fhassuf", "NNS", "x"])
    token = ["cats", "NN"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["cats", "NNS"]
    assert token[1] == "NNS"


def test_tagged_rule_does_not_apply_to_a_different_tag():
    morphology = Morphology()
    list.append(morphology, ["NN", "s", "fhassuf", "NNS", "x"])
    token = ["runs", "VB"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["runs", "VB"]
    assert token[1] == "VB"