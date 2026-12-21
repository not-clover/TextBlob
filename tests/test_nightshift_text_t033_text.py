from textblob._text import Context


class TestContext:
    def test_path_and_load_from_string(self):
        rules = "VB NN prevtag DT"
        context = Context(path=rules)

        assert context.path == rules
        assert list(context) == [["VB", "NN", "prevtag", "DT"]]

    def test_load_from_file(self, tmp_path):
        rule_file = tmp_path / "context-rules.txt"
        rule_file.write_text(";;; contextual rules\n\nVB NN prevtag DT\n", encoding="utf-8")
        context = Context(path=str(rule_file))

        assert context.path == str(rule_file)
        assert list(context) == [["VB", "NN", "prevtag", "DT"]]

    def test_apply_simple_contextual_rule(self):
        context = Context(path="VB NN prevtag NN")
        tokens = [["The", "DT"], ["dog", "NN"], ["runs", "VB"]]

        assert context.apply(tokens) == [
            ["The", "DT"],
            ["dog", "NN"],
            ["runs", "NN"],
        ]

    def test_apply_ignores_mismatched_tags(self):
        context = Context(path="NN NNS prevtag DT")
        tokens = [
            ["The", "DT"],
            ["cat", "NN"],
            ["and", "CC"],
            ["dogs", "NN"],
            ["sat", "VBD"],
        ]

        assert context.apply(tokens) == [
            ["The", "DT"],
            ["cat", "NNS"],
            ["and", "CC"],
            ["dogs", "NN"],
            ["sat", "VBD"],
        ]

    def test_apply_wildcard_rule(self):
        context = Context(path="* RB prevtag DT")
        tokens = [["The", "DT"], ["cat", "NN"], ["big", "JJ"]]

        assert context.apply(tokens) == [
            ["The", "DT"],
            ["cat", "RB"],
            ["big", "JJ"],
        ]

    def test_apply_skips_staart_tags_and_removes_sentinels(self):
        context = Context(path="* RB curwd STAART")
        tokens = [["STAART", "STAART"], ["cat", "NN"]]

        result = context.apply(tokens)

        assert result == [["STAART", "STAART"], ["cat", "NN"]]
        assert len(result) == len(tokens)