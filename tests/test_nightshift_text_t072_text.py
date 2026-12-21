from textblob._text import find_tags


class RecordingContext:
    def __init__(self, result):
        self.result = result
        self.calls = []

    def apply(self, tokens):
        self.calls.append([list(token) for token in tokens])
        return [list(token) for token in self.result]


class RecordingEntities:
    def __init__(self, result):
        self.result = result
        self.calls = []

    def apply(self, tokens):
        self.calls.append([list(token) for token in tokens])
        return [list(token) for token in self.result]


class RecordingModel:
    unknown = ()

    def __init__(self, tag):
        self.tag = tag
        self.calls = []

    def apply(self, token, prev, next):
        self.calls.append((list(token), prev, next))
        return [token[0], self.tag]


def test_context_and_entity_results_are_used_when_model_is_none():
    context = RecordingContext([["alpha", "CONTEXT"]])
    entities = RecordingEntities([["alpha", "CONTEXT-ENTITY"]])

    result = find_tags(
        ["alpha"],
        lexicon={"alpha": "NN"},
        context=context,
        entities=entities,
    )

    assert result == [["alpha", "CONTEXT-ENTITY"]]
    assert context.calls == [[["alpha", "NN"]]]
    assert entities.calls == [[["alpha", "CONTEXT"]]]


def test_model_skips_context_but_entity_result_is_still_used():
    model = RecordingModel("MODEL")
    context = RecordingContext([["alpha", "SHOULD-NOT-BE-USED"]])
    entities = RecordingEntities([["alpha", "MODEL-ENTITY"]])

    result = find_tags(
        ["alpha"],
        model=model,
        context=context,
        entities=entities,
    )

    assert result == [["alpha", "MODEL-ENTITY"]]
    assert model.calls == [(["alpha", None], (None, None), (None, None))]
    assert context.calls == []
    assert entities.calls == [[["alpha", "MODEL"]]]
