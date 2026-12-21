from textblob._text import Morphology


BASE_COMMANDS = (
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


def test_defaults():
    morphology = Morphology()

    expected_commands = {command: True for command in BASE_COMMANDS}
    expected_commands.update({f"f{command}": True for command in BASE_COMMANDS})

    assert morphology.path == ""
    assert morphology.lexicon == {}
    assert morphology.cmd == expected_commands
    assert len(morphology) == 0


def test_default_lexicons_are_independent():
    first = Morphology()
    second = Morphology()

    first.lexicon["cat"] = "NN"

    assert first.lexicon == {"cat": "NN"}
    assert second.lexicon == {}


def test_load_rules_from_temporary_file(tmp_path):
    rule_file = tmp_path / "morphology.txt"
    rule_file.write_text(
        ";;; a comment line\n"
        "\n"
        "ly hassuf RB x\n"
        "NN s fhassuf 1 NNS x\n",
        encoding="utf-8",
    )

    morphology = Morphology(path=str(rule_file))

    assert morphology.path == str(rule_file)
    assert len(morphology) == 2
    assert list(morphology) == [
        ["ly", "hassuf", "RB", "x"],
        ["NN", "s", "fhassuf", "1", "NNS", "x"],
    ]
    assert morphology.apply(["quickly", "JJ"]) == ["quickly", "RB"]


def test_apply_untagged_rule_updates_and_returns_token():
    morphology = Morphology()
    morphology.append("RB", "-ly")
    token = ["quickly", "JJ"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["quickly", "RB"]


def test_apply_tagged_rule_requires_matching_tag():
    morphology = Morphology()
    morphology.append("NNS", "s", tagged="NN")

    assert morphology.apply(["cats", "NN"]) == ["cats", "NNS"]
    assert morphology.apply(["cats", "VB"]) == ["cats", "VB"]


def test_apply_goodleft_rule_uses_next_token():
    morphology = Morphology()
    morphology.append("DT", "the", cmd="goodleft")

    assert morphology.apply(["dog", "NN"], next=("the", "DT")) == ["dog", "DT"]
    assert morphology.apply(["dog", "NN"], next=("cat", "NN")) == ["dog", "NN"]


def test_apply_goodright_rule_uses_previous_token():
    morphology = Morphology()
    morphology.append("NN", "dogs", cmd="goodright")

    assert morphology.apply(["cat", "JJ"], previous=("dogs", "NNS")) == ["cat", "NN"]
    assert morphology.apply(["cat", "JJ"], previous=("cats", "NNS")) == ["cat", "JJ"]


def test_apply_tagged_goodleft_and_goodright_rules():
    left_rule = Morphology()
    left_rule.append("DT", "the", cmd="goodleft", tagged="NN")

    assert left_rule.apply(["dog", "NN"], next=("the", "DT")) == ["dog", "DT"]
    assert left_rule.apply(["dog", "VB"], next=("the", "DT")) == ["dog", "VB"]

    right_rule = Morphology()
    right_rule.append("NN", "dogs", cmd="goodright", tagged="JJ")

    assert right_rule.apply(["cat", "JJ"], previous=("dogs", "NNS")) == ["cat", "NN"]
    assert right_rule.apply(["cat", "VB"], previous=("dogs", "NNS")) == ["cat", "VB"]