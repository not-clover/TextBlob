from textblob._text import Context


class TestContextInsert:
    def test_insert_normalizes_missing_constraints_to_empty_strings(self):
        context = Context()

        assert context.insert(0, "NN", "VB") is None
        assert list(context) == [["NN", "VB", "prevtag", "", ""]]

    def test_insert_normalizes_explicit_empty_constraints(self):
        context = Context()

        context.insert(0, "NN", "VB", x="", y="")

        assert list(context) == [["NN", "VB", "prevtag", "", ""]]

    def test_insert_with_explicit_x_and_without_y(self):
        context = Context()

        context.insert(0, "NN", "VB", cmd="prevtag", x="DT")

        assert list(context) == [["NN", "VB", "prevtag", "DT", ""]]

    def test_insert_with_explicit_x_and_y(self):
        context = Context()

        context.insert(
            0,
            "NN",
            "VB",
            cmd="SURROUNDTAG",
            x="DT",
            y="IN",
        )

        assert list(context) == [["NN", "VB", "SURROUNDTAG", "DT", "IN"]]

    def test_previous_tag_shorthand(self):
        context = Context()

        context.insert(0, "NN < DT", "VB")

        assert list(context) == [["NN", "VB", "prevtag", "DT", ""]]
        tokens = [["The", "DT"], ["dog", "NN"]]
        assert context.apply(tokens) == [["The", "DT"], ["dog", "VB"]]

    def test_next_tag_shorthand(self):
        context = Context()

        context.insert(0, "DT > NN", "VB")

        assert list(context) == [["NN", "VB", "nexttag", "DT", ""]]
        tokens = [["dog", "NN"], ["The", "DT"]]
        assert context.apply(tokens) == [["dog", "VB"], ["The", "DT"]]

    def test_command_is_lowercased_when_rule_is_applied(self):
        context = Context()
        context.insert(0, "NN", "VB", cmd="PrEvTaG", x="DT")

        assert list(context) == [["NN", "VB", "PrEvTaG", "DT", ""]]
        tokens = [["The", "DT"], ["dog", "NN"]]
        assert context.apply(tokens) == [["The", "DT"], ["dog", "VB"]]

    def test_rule_with_y_is_applied_using_lowercase_command(self):
        context = Context()
        context.insert(0, "NN", "VB", cmd="SURROUNDTAG", x="DT", y="IN")
        tokens = [["The", "DT"], ["dog", "NN"], ["park", "IN"]]

        assert context.apply(tokens) == [
            ["The", "DT"],
            ["dog", "VB"],
            ["park", "IN"],
        ]
