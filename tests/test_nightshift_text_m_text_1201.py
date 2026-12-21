from textblob._text import find_tags


class PreviousTokenMorphology:
    """Tag each unknown token according to the token passed as its predecessor."""

    def apply(self, token, previous=(None, None), next=(None, None)):
        if previous[0] is None:
            tag = "FIRST"
        else:
            tag = f"AFTER_{previous[0].upper()}"
        return [token[0], tag]


def test_find_tags_passes_the_actual_previous_token_to_morphology():
    assert find_tags(
        ["alpha", "beta", "gamma"], morphology=PreviousTokenMorphology()
    ) == [
        ["alpha", "FIRST"],
        ["beta", "AFTER_ALPHA"],
        ["gamma", "AFTER_BETA"],
    ]


def test_unknown_titlecase_tokens_use_nnp_outside_german():
    assert find_tags(["Zqx"], language="en") == [["Zqx", "NNP"]]
    assert find_tags(["Zqx"], language="fr") == [["Zqx", "NNP"]]


def test_unknown_titlecase_tokens_use_default_tag_in_german():
    assert find_tags(["Zqx"], language="de") == [["Zqx", "NN"]]