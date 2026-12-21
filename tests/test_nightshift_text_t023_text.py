from textblob._text import Morphology


def test_morphology_defaults():
    morphology = Morphology()

    assert morphology.path == ""
    assert morphology.lexicon == {}
    assert len(morphology) == 0

    commands = {
        "char",
        "haspref",
        "hassuf",
        "addpref",
        "addsuf",
        "deletepref",
        "deletesuf",
        "goodleft",
        "goodright",
    }
    expected_cmd = dict.fromkeys(commands | {"f" + command for command in commands}, True)
    assert morphology.cmd == expected_cmd


def test_morphology_uses_given_lexicon_and_path(tmp_path):
    lexicon = {"cats": "NNS"}
    path = tmp_path / "morphology.txt"
    path.write_text("NN s fhassuf 1 NNS x\n", encoding="utf-8")

    morphology = Morphology(lexicon=lexicon, path=str(path))

    assert morphology.lexicon is lexicon
    assert morphology.path == str(path)


def test_morphology_loads_rules_from_path(tmp_path):
    path = tmp_path / "morphology.txt"
    path.write_text(
        "\n"
        ";;; comment lines and blank lines are ignored\n"
        "NN s fhassuf 1 NNS x\n"
        "ly hassuf 2 RB x\n",
        encoding="utf-8",
    )

    morphology = Morphology(path=str(path))

    assert list(morphology) == [
        ["NN", "s", "fhassuf", "1", "NNS", "x"],
        ["ly", "hassuf", "2", "RB", "x"],
    ]


def test_morphology_apply_untagged_rule_updates_and_returns_token():
    morphology = Morphology()
    morphology.insert(0, "NNS", "s")
    token = ["cats", "NN"]

    result = morphology.apply(token)

    assert list(morphology) == [["s", "hassuf", "NNS", "x"]]
    assert result is token
    assert result == ["cats", "NNS"]


def test_morphology_apply_tagged_rule_updates_and_returns_token():
    morphology = Morphology()
    morphology.insert(0, "NNS", "s", tagged="NN")
    token = ["cats", "NN"]

    result = morphology.apply(token)

    assert list(morphology) == [["NN", "s", "fhassuf", "NNS", "x"]]
    assert result is token
    assert result == ["cats", "NNS"]


def test_morphology_apply_tagged_rule_requires_matching_original_tag():
    morphology = Morphology()
    morphology.insert(0, "NNS", "s", tagged="NN")
    token = ["cats", "NNP"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["cats", "NNP"]