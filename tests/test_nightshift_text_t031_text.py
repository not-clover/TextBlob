from textblob._text import Context


def make_context(*rules):
    return Context(path="\n".join(" ".join(rule) for rule in rules))


def test_context_path_and_loading(tmp_path):
    rules_path = tmp_path / "context-rules.txt"
    rules_path.write_text(
        ";;; contextual rules\n"
        "VBD VB PREVTAG TO\n"
        "\n"
        "NN RB NEXTTAG JJ\n",
        encoding="utf-8",
    )
    context = Context(path=str(rules_path))

    assert context.path == str(rules_path)
    assert list(context) == [
        ["VBD", "VB", "PREVTAG", "TO"],
        ["NN", "RB", "NEXTTAG", "JJ"],
    ]


def test_apply_changes_only_the_token_with_the_matching_context():
    context = make_context(["VBD", "VB", "PREVTAG", "TO"])
    tokens = [
        ["to", "TO"],
        ["walked", "VBD"],
        ["home", "NN"],
        ["talked", "VBD"],
    ]

    assert context.apply(tokens) == [
        ["to", "TO"],
        ["walked", "VB"],
        ["home", "NN"],
        ["talked", "VBD"],
    ]


def test_apply_ignores_mismatched_token_tags():
    context = make_context(["VBN", "VB", "PREVTAG", "TO"])
    tokens = [["to", "TO"], ["walked", "VBD"]]

    assert context.apply(tokens) == [["to", "TO"], ["walked", "VBD"]]


def test_apply_supports_wildcard_source_tags():
    context = make_context(["*", "NN", "NEXTTAG", "TO"])
    tokens = [
        ["dogs", "NNS"],
        ["and", "CC"],
        ["cats", "NNS"],
        ["to", "TO"],
    ]

    assert context.apply(tokens) == [
        ["dogs", "NNS"],
        ["and", "CC"],
        ["cats", "NN"],
        ["to", "TO"],
    ]


def test_staart_sentinels_are_skipped_and_removed():
    context = make_context(
        ["*", "X", "CURWD", "STAART"],
        ["NN", "YY", "PREVTAG", "STAART"],
    )
    tokens = [["alpha", "NN"], ["beta", "NN"]]

    assert context.apply(tokens) == [["alpha", "YY"], ["beta", "NN"]]