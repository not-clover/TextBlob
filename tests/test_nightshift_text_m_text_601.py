from textblob._text import Context


def test_context_preserves_supplied_lexicon():
    lexicon = {"running": "VBG", "cats": "NNS"}

    context = Context(lexicon=lexicon)

    assert context.lexicon is lexicon
    assert context.lexicon == {"running": "VBG", "cats": "NNS"}
