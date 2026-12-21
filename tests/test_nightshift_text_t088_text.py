"""Tests for TaggedString in textblob._text."""

from textblob._text import TOKENS, TaggedString


def test_tagged_string_default_tags_and_language():
    tagged = TaggedString("cat/NN")

    assert tagged == "cat/NN"
    assert tagged.tags == ["word"]
    assert tagged.language is None


def test_tagged_string_inherits_tags_and_language_from_tagged_string():
    source = TaggedString("cat/NN", tags=["word", "pos"], language="en")

    inherited = TaggedString(source)

    assert inherited == "cat/NN"
    assert inherited.tags == ["word", "pos"]
    assert inherited.tags is not source.tags
    assert inherited.language == "en"


def test_tagged_string_source_overrides_explicit_tags_and_language():
    source = TaggedString("cat/NN", tags=["word", "pos"], language="en")

    inherited = TaggedString(source, tags=["ignored"], language="fr")

    assert inherited.tags == ["word", "pos"]
    assert inherited.language == "en"


def test_tagged_string_from_split_list_escapes_slashes_and_joins_sentences():
    tagged = TaggedString(
        [
            [["a/b", "NN"], ["run", "VB"]],
            [["c/d", "NN"]],
        ]
    )

    assert tagged == "a&slash;b/NN run/VB\nc&slash;d/NN"
    assert tagged.tags == ["word"]
    assert tagged.language is None
    assert tagged.split() == [
        [["a/b", "NN"], ["run", "VB"]],
        [["c/d", "NN"]],
    ]


def test_tagged_string_split_with_non_tokens_separator_uses_str_split():
    tagged = TaggedString("cat/NN\ndog/NN")

    assert tagged.split("\n") == ["cat/NN", "dog/NN"]
    assert tagged.split("/") == ["cat", "NN\ndog", "NN"]


def test_tagged_string_split_empty_tokens_returns_empty_list():
    tagged = TaggedString("")

    assert tagged.split() == []
    assert tagged.split(TOKENS) == []