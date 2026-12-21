from textblob._text import TaggedString


def test_tagged_string_uses_default_word_tag():
    result = TaggedString("cat")

    assert result == "cat"
    assert result.tags == ["word"]
    assert result.language is None


def test_tagged_string_preserves_explicit_tags_and_language():
    result = TaggedString(
        "cat/NN", tags=["word", "part-of-speech"], language="en"
    )

    assert result == "cat/NN"
    assert result.tags == ["word", "part-of-speech"]
    assert result.language == "en"
