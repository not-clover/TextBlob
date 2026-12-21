from textblob._text import Context


def test_apply_rule_without_optional_y_uses_empty_string():
    # Rules loaded from a file may have only four fields: TAG1 TAG2 CMD X.
    context = Context(path="NN VB prevtag TO")

    assert list(context) == [["NN", "VB", "prevtag", "TO"]]
    assert context.apply([["to", "TO"], ["run", "NN"]]) == [
        ["to", "TO"],
        ["run", "VB"],
    ]


def test_apply_rule_with_optional_y():
    context = Context()
    context.insert(0, "NN", "VB", "surroundtag", "TO", "IN")

    assert context.apply([["to", "TO"], ["run", "NN"], ["in", "IN"]]) == [
        ["to", "TO"],
        ["run", "VB"],
        ["in", "IN"],
    ]


def test_apply_lowercases_rule_command():
    context = Context()
    context.insert(0, "NN", "VB", "PREVTAG", "TO")

    assert context.apply([["to", "TO"], ["run", "NN"]]) == [
        ["to", "TO"],
        ["run", "VB"],
    ]


def test_insert_previous_tag_shorthand():
    context = Context()
    context.insert(0, "TO < NN", "VB")

    assert list(context) == [["TO", "VB", "prevtag", "NN", ""]]


def test_insert_next_tag_shorthand():
    context = Context()
    context.insert(0, "NN > TO", "VB")

    assert list(context) == [["TO", "VB", "nexttag", "NN", ""]]


def test_insert_with_explicit_x_and_y():
    context = Context()
    context.insert(0, "NN", "VB", cmd="surroundtag", x="TO", y="IN")

    assert list(context) == [["NN", "VB", "surroundtag", "TO", "IN"]]


def test_insert_normalizes_none_x_and_y_to_empty_strings():
    context = Context()
    context.insert(0, "NN", "VB", "prevtag", None, None)

    assert list(context) == [["NN", "VB", "prevtag", "", ""]]


def test_insert_normalizes_empty_string_x_and_y():
    context = Context()
    context.insert(0, "NN", "VB", "nexttag", "", "")

    assert list(context) == [["NN", "VB", "nexttag", "", ""]]


def test_insert_defaults_missing_x_and_y_to_empty_strings():
    context = Context()
    context.insert(0, "NN", "VB")

    assert list(context) == [["NN", "VB", "prevtag", "", ""]]