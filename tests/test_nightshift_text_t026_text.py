"""Tests for morphological rules in :mod:`textblob._text`."""

from textblob._text import Morphology


def test_morphology_defaults_and_custom_path():
    morphology = Morphology()

    assert morphology.lexicon == {}
    assert morphology.path == ""
    assert len(morphology.cmd) == 18
    assert morphology.cmd["char"] is True
    assert morphology.cmd["fchar"] is True
    assert morphology.cmd["hassuf"] is True
    assert morphology.cmd["fhassuf"] is True
    assert morphology.cmd["goodleft"] is True
    assert morphology.cmd["fgoodright"] is True

    custom = Morphology(lexicon={"quickly": "RB"}, path="custom-rules.txt")
    assert custom.lexicon == {"quickly": "RB"}
    assert custom.path == "custom-rules.txt"


def test_morphology_loads_rules_from_temporary_file(tmp_path):
    rule_file = tmp_path / "morphology.txt"
    rule_file.write_text(
        ";;; comment lines and blank lines are ignored\n"
        "\n"
        "ly hassuf 2 RB x\n"
        "NN s fhassuf 1 NNS x\n",
        encoding="utf-8",
    )
    morphology = Morphology(path=str(rule_file))

    assert morphology.path == str(rule_file)
    assert list(morphology) == [
        ["ly", "hassuf", "2", "RB", "x"],
        ["NN", "s", "fhassuf", "1", "NNS", "x"],
    ]


def test_morphology_apply_updates_and_returns_untagged_rule_match():
    morphology = Morphology()
    morphology.append("RB", "-ly")
    token = ["quickly", "NN"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["quickly", "RB"]
    assert token[1] == "RB"


def test_morphology_apply_updates_and_returns_tagged_rule_match():
    morphology = Morphology()
    morphology.append("NNS", "s", tagged="NN")
    token = ["cats", "NN"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["cats", "NNS"]
    assert token[1] == "NNS"


def test_morphology_apply_skips_tagged_rule_for_different_token_tag():
    morphology = Morphology()
    morphology.append("NNS", "s", tagged="NN")
    token = ["cats", "VB"]

    result = morphology.apply(token)

    assert result is token
    assert result == ["cats", "VB"]
    assert token[1] == "VB"