from textblob._text import Context


def test_context_path_loading_reads_rules_from_file(tmp_path):
    path = tmp_path / "context.txt"
    path.write_text(
        "VBD VB PREVTAG TO\n"
        "NN NNS NEXTTAG DT\n"
        ";;; a comment\n"
        "\n",
        encoding="utf-8",
    )

    rules = Context(path=str(path))

    assert rules.path == str(path)
    assert list(rules) == [
        ["VBD", "VB", "PREVTAG", "TO"],
        ["NN", "NNS", "NEXTTAG", "DT"],
    ]


def test_context_applies_simple_prevtag_rule():
    rules = Context()
    rules.append("VBD", "VB", "prevtag", "TO")
    tokens = [["to", "TO"], ["walked", "VBD"], ["home", "NN"]]

    assert rules.apply(tokens) == [
        ["to", "TO"],
        ["walked", "VB"],
        ["home", "NN"],
    ]


def test_context_skips_and_removes_staart_sentinels():
    rules = Context()
    list.extend(
        rules,
        [
            ["*", "NN", "curwd", "STAART"],
            ["NNS", "NNP", "prevtag", "NN"],
        ],
    )
    tokens = [["dogs", "NNS"], ["run", "VBP"]]

    result = rules.apply(tokens)

    assert result == [["dogs", "NNS"], ["run", "VBP"]]
    assert all(word != "STAART" and tag != "STAART" for word, tag in result)


def test_context_ignores_rules_for_mismatched_tags():
    rules = Context()
    rules.append("VBD", "VB", "prevtag", "TO")
    tokens = [["to", "TO"], ["walking", "VBG"]]

    assert rules.apply(tokens) == [["to", "TO"], ["walking", "VBG"]]


def test_context_wildcard_rule_and_only_intended_token_changes():
    rules = Context()
    rules.append("*", "NN", "prevtag", "JJ")
    tokens = [
        ["quick", "JJ"],
        ["brown", "NNS"],
        ["fox", "NN"],
        ["jumps", "VBZ"],
    ]

    assert rules.apply(tokens) == [
        ["quick", "JJ"],
        ["brown", "NN"],
        ["fox", "NN"],
        ["jumps", "VBZ"],
    ]