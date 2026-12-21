from textblob._text import Context


def make_context(tmp_path, rules):
    path = tmp_path / "context.txt"
    path.write_text(rules, encoding="utf-8")
    return Context(path=str(path))


def test_context_path_and_loading(tmp_path):
    context = make_context(
        tmp_path,
        """;;; A comment and blank lines should be ignored.

NN JJ PREVTAG DT
VB VBD NEXTTAG NNS
""",
    )

    assert context.path == str(tmp_path / "context.txt")
    assert list(context) == [
        ["NN", "JJ", "PREVTAG", "DT"],
        ["VB", "VBD", "NEXTTAG", "NNS"],
    ]


def test_apply_simple_contextual_rule_changes_only_matching_token(tmp_path):
    context = make_context(tmp_path, "NN JJ PREVTAG DT\n")
    tokens = [
        ["The", "DT"],
        ["dog", "NN"],
        ["and", "CC"],
        ["cat", "NN"],
    ]

    assert context.apply(tokens) == [
        ["The", "DT"],
        ["dog", "JJ"],
        ["and", "CC"],
        ["cat", "NN"],
    ]


def test_apply_skips_and_removes_staart_sentinels(tmp_path):
    # NEXTTAG would read past the end of the padded token list if the final
    # STAART sentinel were not skipped.
    context = make_context(tmp_path, "NN JJ NEXTTAG DT\n")
    tokens = [["dog", "NN"], ["the", "DT"]]

    result = context.apply(tokens)

    assert result == [["dog", "JJ"], ["the", "DT"]]
    assert len(result) == len(tokens)
    assert all(word != "STAART" and tag != "STAART" for word, tag in result)


def test_apply_ignores_mismatched_tags(tmp_path):
    context = make_context(tmp_path, "NN JJ PREVTAG DT\n")
    tokens = [["The", "DT"], ["cats", "NNS"]]

    assert context.apply(tokens) == [["The", "DT"], ["cats", "NNS"]]


def test_apply_wildcard_rule_changes_any_current_tag(tmp_path):
    context = make_context(tmp_path, "* JJ PREVTAG DT\n")
    tokens = [
        ["The", "DT"],
        ["cats", "NNS"],
        ["dogs", "NN"],
    ]

    assert context.apply(tokens) == [
        ["The", "DT"],
        ["cats", "JJ"],
        ["dogs", "NN"],
    ]