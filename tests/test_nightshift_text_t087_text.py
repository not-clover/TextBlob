from textblob._text import TOKENS, TaggedString


def test_tagged_string_defaults():
    tagged = TaggedString("cat/NN")

    assert tagged == "cat/NN"
    assert tagged.tags == ["word"]
    assert tagged.language is None


def test_tagged_string_preserves_explicit_tags_and_language():
    tagged = TaggedString("gato/NN", tags=["word", "pos"], language="es")

    assert tagged == "gato/NN"
    assert tagged.tags == ["word", "pos"]
    assert tagged.language == "es"


def test_tagged_string_inherits_tags_and_language_from_tagged_string():
    original = TaggedString(
        "the/DT cat/NN", tags=["word", "pos"], language="en"
    )

    inherited = TaggedString(original)

    assert inherited == "the/DT cat/NN"
    assert inherited.tags == ["word", "pos"]
    assert inherited.language == "en"

    inherited.tags.append("chunk")
    assert original.tags == ["word", "pos"]


def test_tagged_string_from_nested_tokens_escapes_slashes_and_joins_sentences():
    tokens = [
        [["I/O", "NNP"], ["runs", "VBZ"]],
        [["fast", "RB"]],
    ]

    tagged = TaggedString(tokens)

    assert tagged == "I&slash;O/NNP runs/VBZ\nfast/RB"
    assert tagged.tags == ["word"]
    assert tagged.language is None
    assert tagged.split(TOKENS) == [
        [["I/O", "NNP"], ["runs", "VBZ"]],
        [["fast", "RB"]],
    ]


def test_tagged_string_split_with_non_tokens_separator():
    tagged = TaggedString("cat/NN dog/NN", tags=["word", "pos"])

    assert tagged.split(" ") == ["cat/NN", "dog/NN"]
    assert tagged.split("/") == ["cat", "NN dog", "NN"]


def test_tagged_string_empty_tokens_split_returns_empty_list():
    tagged = TaggedString("")

    assert tagged.split(TOKENS) == []
    assert tagged.split() == []