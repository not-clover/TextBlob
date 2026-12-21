from textblob._text import Morphology


COMMAND_NAMES = (
    "char",
    "haspref",
    "hassuf",
    "addpref",
    "addsuf",
    "deletepref",
    "deletesuf",
    "goodleft",
    "goodright",
)


def write_rules(tmp_path, contents):
    path = tmp_path / "morphology.txt"
    path.write_text(contents, encoding="utf-8")
    return path


def test_morphology_defaults():
    morphology = Morphology()
    expected_commands = dict.fromkeys(COMMAND_NAMES, True)
    expected_commands.update(
        dict.fromkeys((f"f{name}" for name in COMMAND_NAMES), True)
    )

    assert morphology.path == ""
    assert morphology.lexicon == {}
    assert morphology.cmd == expected_commands
    assert list(morphology) == []


def test_morphology_loads_rules_from_temporary_file(tmp_path):
    path = write_rules(
        tmp_path,
        (
            ";;; Test rules\n"
            "ly hassuf 2 RB x\n"
            "\n"
            "NN s fhassuf 1 NNS x\n"
        ),
    )
    morphology = Morphology(path=str(path))

    assert morphology.path == str(path)
    assert list(morphology) == [
        ["ly", "hassuf", "2", "RB", "x"],
        ["NN", "s", "fhassuf", "1", "NNS", "x"],
    ]


def test_apply_untagged_rule_updates_and_returns_token(tmp_path):
    path = write_rules(tmp_path, "ly hassuf 2 RB x\n")
    morphology = Morphology(path=str(path))
    token = ["quickly", "NN"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["quickly", "RB"]


def test_apply_tagged_rule_updates_and_returns_token(tmp_path):
    path = write_rules(tmp_path, "NN s fhassuf 1 NNS x\n")
    morphology = Morphology(path=str(path))
    token = ["cats", "NN"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["cats", "NNS"]


def test_tagged_rule_requires_matching_source_tag(tmp_path):
    path = write_rules(tmp_path, "NN s fhassuf 1 NNS x\n")
    morphology = Morphology(path=str(path))
    token = ["cats", "VB"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["cats", "VB"]
