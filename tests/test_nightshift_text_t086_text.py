from textblob._text import TaggedString


def test_tagged_string_defaults_to_word_tag_and_no_language():
    tagged = TaggedString("cat")

    assert str(tagged) == "cat"
    assert tagged.tags == ["word"]
    assert tagged.language is None


def test_tagged_string_inherits_tags_and_language_from_existing_tagged_string():
    original = TaggedString("cat/NN", tags=["word", "part-of-speech"], language="en")

    inherited = TaggedString(original)

    assert str(inherited) == "cat/NN"
    assert inherited.tags == ["word", "part-of-speech"]
    assert inherited.language == "en"


def test_tagged_string_from_list_escapes_slashes_and_joins_sentences():
    tagged = TaggedString(
        [
            [["Cats/dogs", "NNS"], ["and/or", "CC"]],
            [["a/b", "DT"], ["x", "NN"]],
        ],
        tags=["word", "part-of-speech"],
        language="en",
    )

    assert str(tagged) == (
        "Cats&slash;dogs/NNS and&slash;or/CC\n"
        "a&slash;b/DT x/NN"
    )
    assert tagged.tags == ["word", "part-of-speech"]
    assert tagged.language == "en"
    assert tagged.split() == [
        [["Cats/dogs", "NNS"], ["and/or", "CC"]],
        [["a/b", "DT"], ["x", "NN"]],
    ]


def test_tagged_string_split_with_non_tokens_separator_uses_str_split():
    tagged = TaggedString("cat/NN dog/NN", tags=["word", "part-of-speech"])

    assert tagged.split(" ") == ["cat/NN", "dog/NN"]


def test_tagged_string_split_with_tokens_separator_returns_empty_list_for_empty_string():
    tagged = TaggedString("")

    assert tagged.split() == []